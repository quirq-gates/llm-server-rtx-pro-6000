#!/usr/bin/env python3
"""MMLU-Pro on the vLLM server at 127.0.0.1:8000, zero-shot chain of thought.

  run_mmlu_pro.py <model> <out-dir> [--extra-body JSON] [--concurrency 256] [--max-tokens 4096]

Questions: mmlu_pro_sample2000.jsonl next to this script, a fixed sample of 2,000 of the
12,032 test questions, split across the 14 subjects in proportion to the full set (seed 20261208).
Prompt and answer extraction follow the official MMLU-Pro evaluation: the model is asked to think
step by step and finish with "the answer is (X)"; the answer is read from that phrase, then from
"Answer: X", then from the last standalone letter A-J. A reply with none counts as wrong.
Greedy decoding (temperature 0). Each answer is appended to answers.jsonl as it arrives, so a run
can resume; summary.json and subjects.csv are written at the end.
"""
import argparse, asyncio, csv, json, math, os, re, time
import aiohttp

HERE = os.path.dirname(os.path.abspath(__file__))
LETTERS = "ABCDEFGHIJ"


def prompt(q):
    opts = "\n".join(f"{LETTERS[i]}. {o}" for i, o in enumerate(q["options"]))
    return (f"The following is a multiple choice question about {q['category']}. Think step by step and then "
            f"finish your answer with \"the answer is (X)\" where X is the correct letter choice.\n\n"
            f"Question: {q['question']}\nOptions:\n{opts}\nAnswer: Let's think step by step.")


def extract(text):
    for pat in (r"answer is \(?([A-J])\)?", r".*[aA]nswer:\s*\(?([A-J])\)?"):
        m = re.search(pat, text or "", re.S)
        if m:
            return m.group(1)
    m = re.search(r"\b([A-J])\b(?!.*\b[A-J]\b)", text or "", re.S)
    return m.group(1) if m else None


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model"); ap.add_argument("out")
    ap.add_argument("--extra-body", default="{}")
    ap.add_argument("--concurrency", type=int, default=256)
    ap.add_argument("--max-tokens", type=int, default=4096)
    ap.add_argument("--limit", type=int, default=0, help="first N questions only (testing)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    qs = [json.loads(l) for l in open(os.path.join(HERE, "mmlu_pro_sample2000.jsonl"))]
    if a.limit:
        qs = qs[: a.limit]
    path = os.path.join(a.out, "answers.jsonl")
    done = {}
    if os.path.exists(path):
        for l in open(path):
            r = json.loads(l); done[r["question_id"]] = r
    todo = [q for q in qs if q["question_id"] not in done]
    extra = json.loads(a.extra_body)
    sem = asyncio.Semaphore(a.concurrency)
    lock = asyncio.Lock()
    t0 = time.time()
    out = open(path, "a")
    n_done = [len(done)]

    async def one(session, q):
        body = {"model": a.model, "messages": [{"role": "user", "content": prompt(q)}],
                "temperature": 0, "max_tokens": a.max_tokens, **extra}
        async with sem:
            t = time.time()
            for attempt in range(3):
                try:
                    async with session.post("http://127.0.0.1:8000/v1/chat/completions", json=body,
                                            timeout=aiohttp.ClientTimeout(total=1800)) as resp:
                        d = await resp.json()
                    break
                except Exception as e:  # retried; a third failure is recorded as an error
                    d = {"error": repr(e)}
                    await asyncio.sleep(2)
        if "choices" in d:
            m = d["choices"][0]["message"]
            text = m.get("content") or ""
            reasoning = m.get("reasoning_content") or m.get("reasoning") or ""
            u = d.get("usage", {})
            pred = extract(text)
            r = {"question_id": q["question_id"], "category": q["category"], "answer": q["answer"], "pred": pred,
                 "correct": pred == q["answer"], "finish_reason": d["choices"][0].get("finish_reason"),
                 "prompt_tokens": u.get("prompt_tokens"), "completion_tokens": u.get("completion_tokens"),
                 "seconds": round(time.time() - t, 3), "response": text, "reasoning": reasoning}
        else:
            r = {"question_id": q["question_id"], "category": q["category"], "answer": q["answer"], "pred": None,
                 "correct": False, "error": str(d.get("error") or d)[:500], "seconds": round(time.time() - t, 3)}
        async with lock:
            out.write(json.dumps(r, ensure_ascii=False) + "\n"); out.flush()
            done[q["question_id"]] = r; n_done[0] += 1
            if n_done[0] % 200 == 0:
                print(f"  {n_done[0]}/{len(qs)}  {time.time() - t0:.0f}s", flush=True)

    conn = aiohttp.TCPConnector(limit=a.concurrency + 8)
    async with aiohttp.ClientSession(connector=conn) as s:
        await asyncio.gather(*(one(s, q) for q in todo))
    out.close()
    wall = time.time() - t0

    rows = [done[q["question_id"]] for q in qs]
    k = sum(r["correct"] for r in rows); n = len(rows)
    lo, hi = wilson(k, n)
    toks = [r.get("completion_tokens") or 0 for r in rows]
    cats = sorted({q["category"] for q in qs})
    with open(os.path.join(a.out, "subjects.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["subject", "questions", "correct", "accuracy", "ci_low", "ci_high"])
        for c in cats:
            rr = [r for r in rows if r["category"] == c]; kk = sum(r["correct"] for r in rr)
            l, h = wilson(kk, len(rr))
            w.writerow([c, len(rr), kk, round(kk / len(rr), 4), round(l, 4), round(h, 4)])
    summary = {"benchmark": "mmlu-pro", "sample": "2,000 of 12,032 test questions, stratified by subject, seed 20261208",
               "model": a.model, "questions": n, "correct": k, "accuracy": round(k / n, 4),
               "ci95": [round(lo, 4), round(hi, 4)],
               "unparsed": sum(1 for r in rows if r["pred"] is None and "error" not in r),
               "errors": sum(1 for r in rows if "error" in r),
               "truncated": sum(1 for r in rows if r.get("finish_reason") == "length"),
               "output_tokens_total": sum(toks), "output_tokens_mean": round(sum(toks) / n, 1),
               "wall_seconds_this_session": round(wall, 1), "extra_body": extra, "temperature": 0,
               "max_tokens": a.max_tokens, "concurrency": a.concurrency,
               "finished": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    json.dump(summary, open(os.path.join(a.out, "summary.json"), "w"), indent=2)
    print(json.dumps({k: summary[k] for k in ["accuracy", "ci95", "unparsed", "errors", "truncated", "output_tokens_mean", "wall_seconds_this_session"]}))


asyncio.run(main())
