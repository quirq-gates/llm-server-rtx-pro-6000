#!/usr/bin/env python3
"""Turn one run_perf.sh result folder into four tidy CSVs for charts.

  python3 analyze.py <results-dir>     ->  <results-dir>/summary/{users,context,longdocs,timeline}.csv

users.csv / longdocs.csv : one row per number of simultaneous users
context.csv              : one row per prompt length (one user)
timeline.csv             : the 1-second server samples, with seconds since start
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
    c = int(os.path.basename(p)[7:10])
    users.append({"users": c, **row(p, f"users c={c}")})
write("users.csv", sorted(users, key=lambda r: r["users"]))

longdocs = []
for p in sorted(glob.glob(os.path.join(run, "longdocs_c*.json"))):
    c = int(os.path.basename(p)[10:13])
    longdocs.append({"users": c, "prompt_tokens": 32768, **row(p, f"longdocs c={c}")})
write("longdocs.csv", sorted(longdocs, key=lambda r: r["users"]))

context = []
for p in sorted(glob.glob(os.path.join(run, "context_*.json"))):
    L = int(os.path.basename(p)[8:15])
    r = row(p, f"context len={L}")
    context.append({"prompt_tokens": L, **r,
                    "prefill_tok_s": round(L / r["ttft_s_p50"]) if r["ttft_s_p50"] else ""})
write("context.csv", sorted(context, key=lambda r: r["prompt_tokens"]))

timeline = [{"seconds": round(float(s["time"]) - t0, 1), "phase": s["phase"],
             "running": s["running"], "waiting": s["waiting"],
             "kv_cache_pct": round(float(s["kv_cache_usage"] or 0) * 100, 1),
             "gpu_util_pct": s["gpu_util"], "gpu_power_w": s["gpu_power_w"]} for s in samples]
write("timeline.csv", timeline)
