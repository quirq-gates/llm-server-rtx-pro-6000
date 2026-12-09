# SWE-bench Verified Mini: qwen4-35b-a3b, run 20261209-002751-smoke-nonet

**1 of 2 tasks resolved (50.0%).** Agent time 3 min with 2 tasks at once; grading 0 min.

Started 20261209-002751 UTC on NVIDIA RTX PRO 6000 Blackwell Server Edition, vLLM image `vllm/vllm-openai:qwen4`. Agent: mini-swe-agent 2.4.6 (swebench_backticks.yaml), at most 250 steps per task and 16384 tokens per reply. Extra request body: `{}`. Grader: swebench 5.0.2.

How the benchmark works and what every file means: [the guide](../../../README.md).

## By difficulty

| Difficulty (time a human would need) | Resolved |
|---|---|
| 15 min - 1 hour | 1 of 2 |

| Repo | Resolved |
|---|---|
| django/django | 1 of 2 |

Median steps per task: 39.0 (resolved tasks: 34). Median time per task: 128.9 s. Median largest prompt: 32766.0 tokens. Replies the harness rejected for bad format: 4.

## Tasks

| Task | Difficulty | Result | Steps | Output tokens | Time (s) | Files |
|---|---|---|---|---|---|---|
| django__django-11790 | 15 min - 1 hour | tests failed (2 target test(s) still fail) | 44 | 29877 | 177.7 | [conversation](trajectories/django__django-11790.md) · [raw](agent/django__django-11790/django__django-11790.traj.json) · [test output](logs/run_evaluation/20261209-002751-smoke-nonet/hosted_vllm__qwen4-35b-a3b/django__django-11790/test_output.txt) · [grade](logs/run_evaluation/20261209-002751-smoke-nonet/hosted_vllm__qwen4-35b-a3b/django__django-11790/report.json) |
| django__django-11815 | 15 min - 1 hour | resolved | 34 | 12113 | 80.1 | [conversation](trajectories/django__django-11815.md) · [raw](agent/django__django-11815/django__django-11815.traj.json) · [test output](logs/run_evaluation/20261209-002751-smoke-nonet/hosted_vllm__qwen4-35b-a3b/django__django-11815/test_output.txt) · [grade](logs/run_evaluation/20261209-002751-smoke-nonet/hosted_vllm__qwen4-35b-a3b/django__django-11815/report.json) |

## Files

| File | What it holds |
|---|---|
| `results.csv` | one row per task: result, why it failed, steps, tokens, largest prompt, time, patch size next to the reference fix's size |
| `summary.json` | the totals above as numbers |
| `trajectories/<task>.md` | the agent's whole conversation, readable: the issue, each step's reasoning, command and output, and the patch |
| `agent/<task>/<task>.traj.json` | the same conversation raw, with every API response and its token counts |
| `agent/preds.json` | the patch submitted for every task |
| `logs/run_evaluation/…/<task>/` | the grader's work: `patch.diff`, `eval.sh` (the test commands), `test_output.txt`, `report.json` |
| `config.yaml`, `meta.json`, `instance_ids.txt` | the exact settings and task list of this run |
| `agent.log`, `grade.log` | console output of both stages |
