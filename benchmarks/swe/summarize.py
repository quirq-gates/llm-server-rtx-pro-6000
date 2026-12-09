#!/usr/bin/env python3
"""Summarize one SWE-bench Verified Mini run folder made by run_swe.sh.

Reads the agent's trajectories (agent/<task>/<task>.traj.json), its predictions
(agent/preds.json) and the grader's per-task reports (logs/run_evaluation/.../report.json),
and writes:
  results.csv          one row per task: resolved or not, why, steps, tokens, time
  summary.json         totals, by difficulty and by repo
  trajectories/<task>.md  the agent's conversation, readable: each turn's reasoning, command and output
  README.md            the run at a glance, with links to every file
"""
import csv
import glob
import json
import os
import statistics
import sys
from collections import defaultdict

run = sys.argv[1].rstrip("/")
here = os.path.dirname(os.path.abspath(__file__))
meta = json.load(open(f"{run}/meta.json"))
tasks = {r["instance_id"]: r for r in csv.DictReader(open(f"{here}/tasks.csv"))}
ids = open(f"{run}/instance_ids.txt").read().split()
preds = json.load(open(f"{run}/agent/preds.json")) if os.path.exists(f"{run}/agent/preds.json") else {}

# A command can print far more than the model is shown (it sees the first and last 5,000
# characters), and the agent stores the full output in the trajectory: one Qwen3.5-9B task wrote
# a 941 MB file. Cut any string over KEEP characters to its start and end, note how much was cut,
# and keep the uncut file compressed next to the results tree (never published).
KEEP = 200_000


def shrink(x):
    if isinstance(x, str) and len(x) > KEEP:
        cut = len(x) - KEEP
        return (x[: KEEP // 2] + f"\n\n[... {cut:,} characters cut from the stored copy; the model saw "
                "only the start and end of this output ...]\n\n" + x[-KEEP // 2:]), True
    if isinstance(x, dict):
        changed = False
        for k in x:
            x[k], c = shrink(x[k])
            changed |= c
        return x, changed
    if isinstance(x, list):
        changed = False
        for i in range(len(x)):
            x[i], c = shrink(x[i])
            changed |= c
        return x, changed
    return x, False


for tp in glob.glob(f"{run}/agent/*/*.traj.json"):
    if os.path.getsize(tp) <= 20_000_000:
        continue
    data, changed = shrink(json.load(open(tp)))
    if changed:
        import gzip
        import shutil
        keep = f"{here}/uncut/{os.path.relpath(tp, here)}.gz"
        os.makedirs(os.path.dirname(keep), exist_ok=True)
        with open(tp, "rb") as src, gzip.open(keep, "wb") as dst:
            shutil.copyfileobj(src, dst)
        json.dump(data, open(tp, "w"), indent=2)
        print(f"shrank {os.path.basename(tp)}; uncut copy in {keep}")

reports = {}
for p in glob.glob(f"{run}/logs/run_evaluation/*/*/*/report.json"):
    reports.update(json.load(open(p)))
# The grader writes no report.json when a patch does not apply; it says so in its log.
apply_failed = set()
if os.path.exists(f"{run}/grade.log"):
    for line in open(f"{run}/grade.log", errors="replace"):
        if "Patch Apply Failed" in line and "Error in evaluation for " in line:
            apply_failed.add(line.split("Error in evaluation for ")[1].split(":")[0].strip())


def text(content):
    if isinstance(content, list):
        return "\n".join(c.get("text", "") for c in content if isinstance(c, dict))
    return content or ""


def outcome(iid, exit_status, patch):
    r = reports.get(iid)
    if not patch or not patch.strip():
        return "no patch", "the agent finished without submitting a change" if exit_status == "Submitted" else f"agent stopped: {exit_status}"
    if r is None:
        if iid in apply_failed:
            return "patch failed to apply", "git apply rejected the patch"
        return "not graded", "no grader report"
    if r.get("resolved"):
        return "resolved", ""
    if not r.get("patch_successfully_applied"):
        return "patch failed to apply", ""
    ts = r.get("tests_status", {})
    f2p_fail = len(ts.get("FAIL_TO_PASS", {}).get("failure", []))
    p2p_fail = len(ts.get("PASS_TO_PASS", {}).get("failure", []))
    parts = []
    if f2p_fail:
        parts.append(f"{f2p_fail} target test(s) still fail")
    if p2p_fail:
        parts.append(f"{p2p_fail} previously passing test(s) broken")
    return "tests failed", "; ".join(parts)


os.makedirs(f"{run}/trajectories", exist_ok=True)
rows = []
for iid in ids:
    t = tasks.get(iid, {})
    tp = f"{run}/agent/{iid}/{iid}.traj.json"
    row = {"instance_id": iid, "repo": t.get("repo", ""), "difficulty": t.get("difficulty", "")}
    if not os.path.exists(tp):
        row.update(result="not run", detail="no trajectory")
        rows.append(row)
        continue
    traj = json.load(open(tp))
    msgs = traj["messages"]
    exit_status = traj["info"].get("exit_status", "")
    patch = (preds.get(iid) or {}).get("model_patch") or traj["info"].get("submission") or ""
    result, detail = outcome(iid, exit_status, patch)

    calls = [m["extra"]["response"] for m in msgs if m.get("extra", {}).get("response")]
    usage = [c.get("usage") or {} for c in calls]
    prompt = [u.get("prompt_tokens") or 0 for u in usage]
    comp = [u.get("completion_tokens") or 0 for u in usage]
    reasoning = [((u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0) for u in usage]
    format_errors = sum(1 for m in msgs if m.get("extra", {}).get("interrupt_type") == "FormatError")
    starts = [c.get("created") for c in calls if c.get("created")]
    ends = [m["extra"]["timestamp"] for m in msgs if m.get("extra", {}).get("timestamp")]
    wall = round(max(ends) - min(starts), 1) if starts and ends else ""
    patch_lines = sum(1 for l in patch.splitlines() if l[:1] in "+-" and l[:3] not in ("+++", "---"))

    row.update(
        result=result, detail=detail, exit_status=exit_status, steps=len(calls), format_errors=format_errors,
        prompt_tokens=sum(prompt), output_tokens=sum(comp), reasoning_tokens=sum(reasoning),
        max_context_tokens=max(prompt) if prompt else 0, wall_s=wall, patch_lines=patch_lines,
        gold_patch_lines=t.get("gold_patch_lines", ""),
    )
    rows.append(row)

    # readable trajectory
    out = [f"# {iid}: {result}\n", f"{t.get('repo','')} · difficulty {t.get('difficulty','')} · "
           f"{row['steps']} steps · {row['output_tokens']} output tokens · {wall} s · exit `{exit_status}`\n"]
    if detail:
        out.append(f"Grader: {detail}\n")
    step = 0
    for m in msgs:
        role, body = m["role"], text(m.get("content"))
        if role == "system":
            continue
        if role == "user" and step == 0 and "<pr_description>" in body:
            issue = body.split("<pr_description>")[1].split("</pr_description>")[0]
            out.append("## Task\n\n" + issue.strip().replace("Consider the following PR description:", "").strip() + "\n")
            continue
        if role == "assistant":
            step += 1
            reason = (m["extra"]["response"]["choices"][0]["message"].get("reasoning_content")
                      or m["extra"]["response"]["choices"][0]["message"].get("reasoning") or "") if m.get("extra", {}).get("response") else ""
            out.append(f"## Step {step}\n")
            if reason:
                out.append("<details><summary>model reasoning</summary>\n\n```\n" + reason.strip() + "\n```\n</details>\n")
            out.append(body.strip() + "\n")
            for a in m.get("extra", {}).get("actions") or []:
                cmd = a.get("command", "") if isinstance(a, dict) else str(a)
                if cmd and cmd not in body:  # tool-calling mode: the command is in the tool call
                    out.append("Tool call `bash`:\n\n```bash\n" + cmd.strip() + "\n```\n")
        elif role == "user" or role == "tool":
            if m.get("extra", {}).get("interrupt_type") == "FormatError":
                step += 1
                out.append(f"## Step {step}: format error\n\nThe model wrote:\n\n````\n{m['extra'].get('model_response','').strip()}\n````\n\nThe harness replied:\n\n````\n{body.strip()}\n````\n")
            else:
                out.append("Output:\n\n````\n" + body.strip() + "\n````\n")
        elif role == "exit":
            out.append(f"## Submitted patch\n\n```diff\n{patch.strip()}\n```\n" if patch.strip() else "## No patch submitted\n")
    open(f"{run}/trajectories/{iid}.md", "w").write("\n".join(out))

cols = ["instance_id", "repo", "difficulty", "result", "detail", "exit_status", "steps", "format_errors",
        "prompt_tokens", "output_tokens", "reasoning_tokens", "max_context_tokens", "wall_s",
        "patch_lines", "gold_patch_lines"]
with open(f"{run}/results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)

ran = [r for r in rows if r["result"] != "not run"]
solved = [r for r in ran if r["result"] == "resolved"]


def group(key):
    g = defaultdict(lambda: [0, 0])
    for r in rows:
        g[r[key]][1] += 1
        g[r[key]][0] += r["result"] == "resolved"
    return {k: {"resolved": v[0], "tasks": v[1]} for k, v in sorted(g.items())}


def med(k, rs):
    v = [r[k] for r in rs if r.get(k) not in ("", None)]
    return round(statistics.median(v), 1) if v else None


agent_s = int(open(f"{run}/agent_seconds").read()) if os.path.exists(f"{run}/agent_seconds") else None
grade_s = int(open(f"{run}/grade_seconds").read()) if os.path.exists(f"{run}/grade_seconds") else None
outcomes = defaultdict(int)
for r in rows:
    outcomes[r["result"]] += 1
summary = {
    **{k: meta[k] for k in ("model", "started", "extra_body", "workers", "step_limit", "max_tokens")},
    "mode": meta.get("mode", "text"),
    "tasks": len(rows), "resolved": len(solved),
    "resolved_pct": round(100 * len(solved) / len(rows), 1) if rows else 0,
    "outcomes": dict(outcomes),
    "by_difficulty": group("difficulty"), "by_repo": group("repo"),
    "median_steps": med("steps", ran), "median_steps_resolved": med("steps", solved),
    "median_wall_s": med("wall_s", ran), "median_max_context_tokens": med("max_context_tokens", ran),
    "format_errors": sum(r.get("format_errors", 0) for r in ran),
    "output_tokens": sum(r.get("output_tokens", 0) for r in ran),
    "prompt_tokens": sum(r.get("prompt_tokens", 0) for r in ran),
    "agent_seconds": agent_s, "grade_seconds": grade_s,
    "output_tokens_per_s_overall": round(sum(r.get("output_tokens", 0) for r in ran) / agent_s, 1) if agent_s else None,
}
json.dump(summary, open(f"{run}/summary.json", "w"), indent=2)

name = os.path.basename(run)
order = ["<15 min fix", "15 min - 1 hour", "1-4 hours", ">4 hours"]
L = [f"# SWE-bench Verified Mini: {meta['model']}, run {name}\n",
     f"**{len(solved)} of {len(rows)} tasks resolved ({summary['resolved_pct']}%).** "
     f"Agent time {agent_s // 60 if agent_s else '?'} min with {meta['workers']} tasks at once; grading {grade_s // 60 if grade_s else '?'} min.\n",
     f"Started {meta['started']} UTC on {meta['gpu']}, vLLM image `{meta['image']}`. "
     f"Agent: {meta['agent']}, {meta.get('mode', 'text')} mode, at most {meta['step_limit']} steps per task and {meta['max_tokens']} tokens per reply. "
     f"Extra request body: `{json.dumps(meta['extra_body'])}`. Grader: {meta['grader']}.\n",
     "How the benchmark works and what every file means: [the guide](../../../README.md).\n",
     "## By difficulty\n", "| Difficulty (time a human would need) | Resolved |", "|---|---|"]
for d in order:
    if d in summary["by_difficulty"]:
        v = summary["by_difficulty"][d]
        L.append(f"| {d} | {v['resolved']} of {v['tasks']} |")
L += ["", "| Repo | Resolved |", "|---|---|"]
for k, v in summary["by_repo"].items():
    L.append(f"| {k} | {v['resolved']} of {v['tasks']} |")
L += ["", f"Median steps per task: {summary['median_steps']} (resolved tasks: {summary['median_steps_resolved']}). "
      f"Median time per task: {summary['median_wall_s']} s. Median largest prompt: {summary['median_max_context_tokens']} tokens. "
      f"Replies the harness rejected for bad format: {summary['format_errors']}.\n",
      "## Tasks\n",
      "| Task | Difficulty | Result | Steps | Output tokens | Time (s) | Files |", "|---|---|---|---|---|---|---|"]
for r in rows:
    iid = r["instance_id"]
    res = r["result"] + (f" ({r['detail']})" if r.get("detail") else "")
    files = f"[conversation](trajectories/{iid}.md) · [raw](agent/{iid}/{iid}.traj.json)"
    g = glob.glob(f"{run}/logs/run_evaluation/*/*/{iid}")
    if g:
        rel = os.path.relpath(g[0], run)
        files += f" · [test output]({rel}/test_output.txt) · [grade]({rel}/report.json)"
    L.append(f"| {iid} | {r['difficulty']} | {res} | {r.get('steps','')} | {r.get('output_tokens','')} | {r.get('wall_s','')} | {files} |")
L += ["", "## Files\n",
      "| File | What it holds |", "|---|---|",
      "| `results.csv` | one row per task: result, why it failed, steps, tokens, largest prompt, time, patch size next to the reference fix's size |",
      "| `summary.json` | the totals above as numbers |",
      "| `trajectories/<task>.md` | the agent's whole conversation, readable: the issue, each step's reasoning, command and output, and the patch |",
      "| `agent/<task>/<task>.traj.json` | the same conversation raw, with every API response and its token counts |",
      "| `agent/preds.json` | the patch submitted for every task |",
      "| `logs/run_evaluation/…/<task>/` | the grader's work: `patch.diff`, `eval.sh` (the test commands), `test_output.txt`, `report.json` |",
      "| `config.yaml`, `meta.json`, `instance_ids.txt` | the exact settings and task list of this run |",
      "| `agent.log`, `grade.log` | console output of both stages |"]
open(f"{run}/README.md", "w").write("\n".join(L) + "\n")
print(f"{meta['model']}: {len(solved)}/{len(rows)} resolved -> {run}/README.md")
