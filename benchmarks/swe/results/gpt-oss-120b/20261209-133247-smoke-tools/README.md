# SWE-bench Verified Mini: gpt-oss-120b, run 20261209-133247-smoke-tools

**0 of 2 tasks resolved (0.0%).** Agent time 1 min with 2 tasks at once; grading 0 min.

Started 20261209-133247 UTC on NVIDIA RTX PRO 6000 Blackwell Server Edition, vLLM image `vllm/vllm-openai:latest`. Agent: mini-swe-agent 2.4.6 (swebench.yaml), tools mode, at most 250 steps per task and 16384 tokens per reply. Extra request body: `{"reasoning_effort": "medium"}`. Grader: swebench 5.0.2.

How the benchmark works and what every file means: [the guide](../../../README.md).

## By difficulty

| Difficulty (time a human would need) | Resolved |
|---|---|
| 15 min - 1 hour | 0 of 2 |

| Repo | Resolved |
|---|---|
| django/django | 0 of 2 |

Median steps per task: 31.0 (resolved tasks: None). Median time per task: 62.6 s. Median largest prompt: 14131.5 tokens. Replies the harness rejected for bad format: 20.

## Tasks

| Task | Difficulty | Result | Steps | Output tokens | Time (s) | Files |
|---|---|---|---|---|---|---|
| django__django-11790 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 30 | 6435 | 42.0 | [conversation](trajectories/django__django-11790.md) · [raw](agent/django__django-11790/django__django-11790.traj.json) |
| django__django-11815 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 32 | 12867 | 83.3 | [conversation](trajectories/django__django-11815.md) · [raw](agent/django__django-11815/django__django-11815.traj.json) |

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
