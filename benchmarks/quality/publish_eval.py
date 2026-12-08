#!/usr/bin/env python3
"""Publish one finished MMLU-Pro result to the benchmark repo and the dashboard (local helper).

  publish_eval.py <result-dir> [--no-push]

1. Copies answers.jsonl, subjects.csv, summary.json and compose.yaml to
   /data/llm-server/benchmarks/quality/results/<model>/<run>/ (plus the eval scripts and the
   question sample), redacts secret-looking strings, commits and pushes.
2. Writes evals/<model>__mmlu-pro__<ts>/ in the dashboard (meta.json, subjects.csv, answers.csv)
   and the question file evals/questions/mmlu-pro-sample2000.jsonl, runs the tests and the build,
   commits and pushes (Vercel redeploys).
"""
import csv, getpass, json, os, re, shutil, subprocess, sys, time

Q = "/data/benchmarks/quality"
REPO = "/data/llm-server"
DASH = "/data/repos/llm-benchmark-dashboard"
GH = "https://github.com/quirq-gates/llm-server-rtx-pro-6000"
ENV = {**os.environ, "PATH": "/data/tools/node/bin:" + os.environ["PATH"],
       "GIT_AUTHOR_NAME": "quirq-gates", "GIT_AUTHOR_EMAIL": "333820652+quirq-gates@users.noreply.github.com",
       "GIT_COMMITTER_NAME": "quirq-gates", "GIT_COMMITTER_EMAIL": "333820652+quirq-gates@users.noreply.github.com"}
TRAILER = "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"


def sh(cmd, cwd):
    print("+", " ".join(cmd) if isinstance(cmd, list) else cmd, flush=True)
    return subprocess.run(cmd, cwd=cwd, env=ENV, check=True, text=True, capture_output=True).stdout


def push(cwd):
    for i in range(4):
        try:
            sh(["git", "push", "origin", "HEAD"], cwd); return
        except subprocess.CalledProcessError as e:
            print(e.stderr, flush=True)
            if "secret" in (e.stderr or "").lower() or "GH013" in (e.stderr or ""):
                raise SystemExit("push protection blocked the push; fix by hand")
            time.sleep(2 ** (i + 1))
    raise SystemExit("push failed")


def thinking(body):
    if "reasoning_effort" in body:
        return f"Reasoning effort {body['reasoning_effort']} (lowest the model offers)" if body["reasoning_effort"] == "low" else f"Thinking off (reasoning_effort {body['reasoning_effort']})"
    if body.get("chat_template_kwargs", {}).get("enable_thinking") is False:
        return "Thinking off (enable_thinking false)"
    return "Default chat template"


def main():
    src = os.path.abspath(sys.argv[1]); no_push = "--no-push" in sys.argv
    model = os.path.basename(os.path.dirname(src)); run = os.path.basename(src)
    ts = run.split("__")[1]
    s = json.load(open(os.path.join(src, "summary.json")))
    assert s["questions"] == 2000 and s["errors"] == 0, f"incomplete or errored run: {s['questions']} questions, {s['errors']} errors"

    # 1. benchmark repo
    dst = os.path.join(REPO, "benchmarks/quality/results", model, run)
    os.makedirs(dst, exist_ok=True)
    for f in ["answers.jsonl", "subjects.csv", "summary.json", "compose.yaml"]:
        shutil.copy(os.path.join(src, f), dst)
    for f in ["run_mmlu_pro.py", "run_all_mmlu.sh", "mmlu_pro_sample2000.jsonl", "publish_eval.py"]:
        shutil.copy(os.path.join(Q, f), os.path.join(REPO, "benchmarks/quality", f))
    print(sh(["python3", os.path.join(REPO, "benchmarks/perf/redact_secrets.py"), dst], REPO))
    leak = subprocess.run(["grep", "-rlF", "-e", getpass.getuser(), "-e", os.uname().nodename, dst], capture_output=True, text=True).stdout
    assert not leak.strip(), f"private string found in {leak}"
    sh(["git", "add", "benchmarks/quality"], REPO)
    acc = f"{100 * s['accuracy']:.1f}%"
    sh(["git", "commit", "-q", "-m", f"Add {model} MMLU-Pro result: {acc} of 2,000 questions" + TRAILER], REPO)
    if not no_push: push(REPO)
    sha = sh(["git", "rev-parse", "HEAD"], REPO).strip()

    # 2. dashboard
    eid = f"{model}__mmlu-pro__{ts}"
    ed = os.path.join(DASH, "evals", eid)
    os.makedirs(ed, exist_ok=True)
    qd = os.path.join(DASH, "evals/questions")
    os.makedirs(qd, exist_ok=True)
    qf = os.path.join(qd, "mmlu-pro-sample2000.jsonl")
    if not os.path.exists(qf):
        with open(qf, "w") as out:
            for l in open(os.path.join(Q, "mmlu_pro_sample2000.jsonl")):
                q = json.loads(l)
                out.write(json.dumps({k: q[k] for k in ["question_id", "category", "src", "question", "options", "answer"]}, ensure_ascii=False) + "\n")
    shutil.copy(os.path.join(src, "subjects.csv"), ed)
    rows = [json.loads(l) for l in open(os.path.join(dst, "answers.jsonl"))]
    with open(os.path.join(ed, "answers.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["question_id", "pred", "correct", "tokens", "finish"])
        for r in sorted(rows, key=lambda r: r["question_id"]):
            w.writerow([r["question_id"], r.get("pred") or "", 1 if r["correct"] else 0, r.get("completion_tokens") or "", r.get("finish_reason") or ""])
    image = re.search(r"^\s*image:\s*(\S+)", open(os.path.join(src, "compose.yaml")).read(), re.M)
    meta = {
        "eval_id": eid, "benchmark": "mmlu-pro", "name": "MMLU-Pro", "date": s["finished"], "model_id": model,
        "sample": s["sample"], "questions": s["questions"], "correct": s["correct"], "accuracy": s["accuracy"], "ci95": s["ci95"],
        "unparsed": s["unparsed"], "errors": s["errors"], "truncated": s["truncated"],
        "output_tokens_mean": s["output_tokens_mean"], "output_tokens_total": s["output_tokens_total"],
        "wall_seconds": s["wall_seconds_this_session"], "max_tokens": s["max_tokens"], "concurrency": s["concurrency"],
        "settings": [thinking(s["extra_body"]), "Zero-shot chain of thought, official MMLU-Pro prompt and answer extraction",
                     f"Greedy (temperature 0), up to {s['max_tokens']:,} tokens per answer, {s['concurrency']} questions at once",
                     f"Same vLLM server settings as the speed runs ({image.group(1) if image else 'vLLM'})"],
        "source": f"{GH}/blob/{sha}/benchmarks/quality/results/{model}/{run}/answers.jsonl",
        "results": f"{GH}/tree/{sha}/benchmarks/quality/results/{model}/{run}",
    }
    json.dump(meta, open(os.path.join(ed, "meta.json"), "w"), indent=2, ensure_ascii=False)
    print(sh(["npm", "test", "--silent"], DASH)[-300:])
    print(sh(["npm", "run", "build", "--silent"], DASH))
    sh(["git", "add", "evals"], DASH)
    sh(["git", "commit", "-q", "-m", f"Add {model} MMLU-Pro result: {acc}" + TRAILER], DASH)
    if not no_push: push(DASH)
    print(f"published {eid}: {acc} (CI {s['ci95']}), source {sha[:7]}")


main()
