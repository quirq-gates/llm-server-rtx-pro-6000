#!/usr/bin/env python3
"""Turn one run_perf.sh result folder into tidy files for people and charts.

  python3 analyze.py <results-dir>

summary/users.csv / longdocs.csv : one row per number of simultaneous users
summary/context.csv              : one row per prompt length (one user)
summary/timeline.csv             : the 1-second server samples, with seconds since start
requests/<step>.csv              : one row per request: tokens in and out, time to first token,
                                   writing speed, total time, time queued, error
answers/<step>.jsonl             : one line per request: the prompt (or an excerpt of it), the answer
                                   the model wrote, and its token counts

requests/ and answers/ need the per-request detail that run_perf.sh saves with --save-detailed
(runs from before that keep only total time and queue time per request).
"""
import csv, glob, json, os, sys

run = sys.argv[1].rstrip("/")
out = os.path.join(run, "summary")
os.makedirs(out, exist_ok=True)
meta = json.load(open(os.path.join(run, "meta.json")))

# --- server samples: peak running / waiting / KV use per step ---
samples = list(csv.DictReader(open(os.path.join(run, "samples.csv"))))
t0 = float(samples[0]["time"]) if samples else 0.0
peaks = {}
for s in samples:
    p = peaks.setdefault(s["phase"], {"running": 0, "waiting": 0, "kv": 0.0, "gpu_util": 0, "power": 0.0})
    p["running"] = max(p["running"], int(float(s["running"] or 0)))
    p["waiting"] = max(p["waiting"], int(float(s["waiting"] or 0)))
    p["kv"] = max(p["kv"], float(s["kv_cache_usage"] or 0))
    p["gpu_util"] = max(p["gpu_util"], int(float(s["gpu_util"] or 0)))
    p["power"] = max(p["power"], float(s["gpu_power_w"] or 0))


def row(path, phase):
    d = json.load(open(path))
    done = d.get("completed", 0) or 0
    pk = peaks.get(phase, {})
    tpot50 = d.get("p50_tpot_ms") or 0
    return {
        "model": meta["model"],
        "completed": done,
        "failed": d.get("failed", 0),
        "duration_s": round(d["duration"], 1),
        "requests_per_s": round(d["request_throughput"], 2),
        "total_output_tok_s": round(d["output_throughput"], 1),
        "per_user_tok_s_p50": round(1000 / tpot50, 1) if tpot50 else "",
        "per_user_tok_s_p90_slowest": round(1000 / d["p90_tpot_ms"], 1) if d.get("p90_tpot_ms") else "",
        "ttft_s_p50": round(d["p50_ttft_ms"] / 1000, 3),
        "ttft_s_p90": round(d["p90_ttft_ms"] / 1000, 3),
        "ttft_s_p99": round(d["p99_ttft_ms"] / 1000, 3),
        "tpot_ms_p50": round(tpot50, 2),
        "tpot_ms_p90": round(d.get("p90_tpot_ms", 0), 2),
        "e2e_s_p50": round(d["p50_e2el_ms"] / 1000, 2),
        "e2e_s_p90": round(d["p90_e2el_ms"] / 1000, 2),
        "avg_input_tok": round(d["total_input_tokens"] / done) if done else "",
        "avg_output_tok": round(d["total_output_tokens"] / done) if done else "",
        "spec_accept_len": round(d.get("spec_decode_acceptance_length") or 0, 2),
        "peak_running": pk.get("running", ""),
        "peak_waiting": pk.get("waiting", ""),
        "peak_kv_cache_pct": round(pk.get("kv", 0) * 100, 1),
        "peak_gpu_power_w": round(pk.get("power", 0)),
    }


def write(name, rows):
    if not rows:
        return
    with open(os.path.join(out, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


users = []
for p in sorted(glob.glob(os.path.join(run, "users_c*.json"))):
    c = int(os.path.basename(p)[len("users_c"):-len(".json")])
    users.append({"users": c, **row(p, f"users c={c}")})
write("users.csv", sorted(users, key=lambda r: r["users"]))

longdocs = []
for p in sorted(glob.glob(os.path.join(run, "longdocs_c*.json"))):
    c = int(os.path.basename(p)[len("longdocs_c"):-len(".json")])
    longdocs.append({"users": c, "prompt_tokens": 32768, **row(p, f"longdocs c={c}")})
write("longdocs.csv", sorted(longdocs, key=lambda r: r["users"]))

context = []
for p in sorted(glob.glob(os.path.join(run, "context_*.json"))):
    L = int(os.path.basename(p)[len("context_"):-len(".json")])
    r = row(p, f"context len={L}")
    context.append({"prompt_tokens": L, **r,
                    "prefill_tok_s": round(L / r["ttft_s_p50"]) if r["ttft_s_p50"] else ""})
write("context.csv", sorted(context, key=lambda r: r["prompt_tokens"]))

timeline = [{"seconds": round(float(s["time"]) - t0, 1), "phase": s["phase"],
             "running": s["running"], "waiting": s["waiting"],
             "kv_cache_pct": round(float(s["kv_cache_usage"] or 0) * 100, 1),
             "gpu_util_pct": s["gpu_util"], "gpu_power_w": s["gpu_power_w"]} for s in samples]
write("timeline.csv", timeline)


# --- per-request files ---------------------------------------------------------------------------
req_dir, ans_dir = os.path.join(run, "requests"), os.path.join(run, "answers")
os.makedirs(req_dir, exist_ok=True)
n_req = n_ans = 0
for p in sorted(glob.glob(os.path.join(run, "*_*.json"))):
    step = os.path.basename(p)[:-5]
    if not step.split("_")[0] in ("users", "context", "longdocs"):
        continue
    d = json.load(open(p))
    lat, qt = d.get("latencies") or [], d.get("queue_times") or []
    detailed = "ttfts" in d
    rows = []
    for i in range(len(lat)):
        r = {"i": i}
        if detailed:
            out_n, ttft = d["output_lens"][i], d["ttfts"][i]
            itl = sorted(d["itls"][i]) if d["itls"][i] else []
            r.update({
                "input_tokens": d["input_lens"][i], "output_tokens": out_n,
                "ttft_s": round(ttft, 4) if ttft else "",
                "writing_tok_s": round((out_n - 1) / (lat[i] - ttft), 1) if out_n > 1 and lat[i] > ttft > 0 else "",
                "itl_median_ms": round(itl[len(itl) // 2] * 1000, 2) if itl else "",
                "itl_max_ms": round(itl[-1] * 1000, 2) if itl else "",
            })
        r.update({"total_s": round(lat[i], 4), "queued_s": round(qt[i], 4) if i < len(qt) else ""})
        if detailed:
            r["error"] = (d["errors"][i] or "").strip().replace("\n", " ")[:300]
        rows.append(r)
    if rows:
        with open(os.path.join(req_dir, step + ".csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        n_req += 1
    if detailed:
        os.makedirs(ans_dir, exist_ok=True)
        pf = os.path.join(run, "prompts", step + ".jsonl")
        prompts = [json.loads(l) for l in open(pf)] if os.path.exists(pf) else []
        with open(os.path.join(ans_dir, step + ".jsonl"), "w") as f:
            for i, text in enumerate(d["generated_texts"]):
                pr = prompts[i] if i < len(prompts) else {}
                line = {"i": i}
                if "prompt" in pr: line["prompt"] = pr["prompt"]
                if "prompt_excerpt" in pr: line["prompt_excerpt"] = pr["prompt_excerpt"]
                line.update({"input_tokens": d["input_lens"][i], "output_tokens": d["output_lens"][i],
                             "answer": text, "error": d["errors"][i] or ""})
                f.write(json.dumps(line, ensure_ascii=False) + "\n")
        n_ans += 1
print(f"requests/: {n_req} files" + (f", answers/: {n_ans} files" if n_ans else ""))


# --- README.md for this results folder ------------------------------------------------------------
TESTS = {
    "users": "Real ChatGPT conversations (ShareGPT): many people chatting at once",
    "context": "One person, one exact-length prompt of random tokens: how prompt length changes the wait",
    "longdocs": "Many people each sending a 32,768-token document",
}
steps = []
if os.path.exists(os.path.join(run, "steps.tsv")):
    steps = list(csv.DictReader(open(os.path.join(run, "steps.tsv")), delimiter="\t"))
seed_of = {s["step"]: s["seed"] for s in steps}
summ = {}
for name, key in (("users", "users"), ("longdocs", "users"), ("context", "prompt_tokens")):
    f = os.path.join(out, name + ".csv")
    if os.path.exists(f):
        for r in csv.DictReader(open(f)):
            step = (f"users_c{int(r[key]):03d}" if name == "users" else f"longdocs_c{int(r[key]):03d}" if name == "longdocs"
                    else f"context_{int(r[key]):07d}")
            summ[step] = r
detailed = bool(glob.glob(os.path.join(run, "answers", "*.jsonl")))
L = []
L.append(f"# {meta['model']} benchmark run {os.path.basename(run)}\n")
L.append(f"Started {meta.get('started', '?')} on {meta.get('gpu', '?')}"
         + (f", vLLM image `{meta['image']}`" if meta.get("image") else "")
         + f". Extra request body: `{json.dumps(meta.get('extra_body'))}`.\n")
L.append("How the benchmark works, what each test asks and what every column means: "
         "[benchmarks/perf/README.md](../../../README.md).\n")
if not detailed:
    L.append("> This run was made before the runner saved per-request detail. Each step keeps its "
             "totals and percentiles, and per request only total time and time queued "
             "(`requests/`). The prompts in `prompts/` were rebuilt afterwards from each step's seed "
             "(`prompts_for_run.sh`), so they are the ones this run sent; the model's answers were not "
             "saved.\n")
L.append("## Steps\n")
L.append("| Step | Test | Seed | Requests | Failed | Per person tok/s | Total tok/s | First token, median | Files |")
L.append("|---|---|---|---|---|---|---|---|---|")
for test in ("users", "context", "longdocs"):
    for p in sorted(glob.glob(os.path.join(run, f"{test}_*.json"))):
        step = os.path.basename(p)[:-5]
        r = summ.get(step, {})
        files = [f"[result]({step}.json)", f"[log]({step}.log)"]
        for sub, ext, label in (("prompts", "jsonl", "prompts"), ("requests", "csv", "per request"), ("answers", "jsonl", "answers")):
            if os.path.exists(os.path.join(run, sub, f"{step}.{ext}")):
                files.append(f"[{label}]({sub}/{step}.{ext})")
        ttft = r.get("ttft_s_p50", "")
        L.append(f"| {step} | {test} | {seed_of.get(step, '')} | {r.get('completed', '')} | {r.get('failed', '')} | "
                 f"{r.get('per_user_tok_s_p50', '')} | {r.get('total_output_tok_s', '')} | {ttft + ' s' if ttft else ''} | {' · '.join(files)} |")
L.append("")
L.append("Tests: " + "; ".join(f"**{k}**: {v}" for k, v in TESTS.items()) + ".\n")
L.append("## Files\n")
L.append("| File | What it holds |")
L.append("|---|---|")
for f, what in (
    ("meta.json", "model, start time, GPU, vLLM image and the extra request body sent with every chat request"),
    ("models.json", "the server's `/v1/models` answer at the start: served model name and maximum context"),
    ("steps.tsv", "one line per step: name, test, seed, start and end time (UTC) and the full `vllm bench serve` command"),
    ("<step>.json", "the raw `vllm bench serve` result: totals, percentiles"
     + (", and per-request lists (input and output tokens, time to first token, gaps between tokens, total time, answer text, error)" if detailed else ", and per-request total and queue times")),
    ("<step>.log", "what `vllm bench serve` printed for the step"),
    ("prompts/<step>.jsonl", "the prompts the step sent: full text for ShareGPT steps, a 400-character excerpt for random-token steps"),
    ("requests/<step>.csv", "one row per request, made from `<step>.json`"),
    ("answers/<step>.jsonl", "one line per request: prompt, answer and token counts" if detailed else "(not saved for this run)"),
    ("samples.csv", "the server, sampled every second: requests running and waiting, KV-cache use, GPU load, memory and power"),
    ("summary/*.csv", "one row per step (users, context, longdocs) and the samples with seconds since start (timeline); the dashboard draws these"),
    ("server-kv-cache.log", "vLLM's startup lines on how its KV cache is laid out, where present"),
):
    if f.startswith(("<step>", "prompts", "requests", "answers", "summary")) or os.path.exists(os.path.join(run, f)):
        L.append(f"| `{f}` | {what} |")
open(os.path.join(run, "README.md"), "w").write("\n".join(L) + "\n")
print("README.md written")
