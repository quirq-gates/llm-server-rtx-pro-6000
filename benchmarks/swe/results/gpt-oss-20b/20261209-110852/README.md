# SWE-bench Verified Mini: gpt-oss-20b, run 20261209-110852

**1 of 50 tasks resolved (2.0%).** Agent time 1 min with 8 tasks at once; grading 0 min.

Started 20261209-110852 UTC on NVIDIA RTX PRO 6000 Blackwell Server Edition, vLLM image `vllm/vllm-openai:latest`. Agent: mini-swe-agent 2.4.6 (swebench_backticks.yaml), text mode, at most 250 steps per task and 16384 tokens per reply. Extra request body: `{"reasoning_effort": "medium"}`. Grader: swebench 5.0.2.

How the benchmark works and what every file means: [the guide](../../../README.md).

## By difficulty

| Difficulty (time a human would need) | Resolved |
|---|---|
| <15 min fix | 0 of 19 |
| 15 min - 1 hour | 1 of 23 |
| 1-4 hours | 0 of 7 |
| >4 hours | 0 of 1 |

| Repo | Resolved |
|---|---|
| django/django | 1 of 25 |
| sphinx-doc/sphinx | 0 of 25 |

Median steps per task: 5.0 (resolved tasks: 21). Median time per task: 2.4 s. Median largest prompt: 5298.5 tokens. Replies the harness rejected for bad format: 240.

## Tasks

| Task | Difficulty | Result | Steps | Output tokens | Time (s) | Files |
|---|---|---|---|---|---|---|
| django__django-11790 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 6 | 712 | 4.6 | [conversation](trajectories/django__django-11790.md) · [raw](agent/django__django-11790/django__django-11790.traj.json) |
| django__django-11815 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 13 | 3690 | 19.1 | [conversation](trajectories/django__django-11815.md) · [raw](agent/django__django-11815/django__django-11815.traj.json) |
| django__django-11848 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 3 | 150 |  | [conversation](trajectories/django__django-11848.md) · [raw](agent/django__django-11848/django__django-11848.traj.json) |
| django__django-11880 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 3 | 349 |  | [conversation](trajectories/django__django-11880.md) · [raw](agent/django__django-11880/django__django-11880.traj.json) |
| django__django-11885 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 5 | 471 | 1.8 | [conversation](trajectories/django__django-11885.md) · [raw](agent/django__django-11885/django__django-11885.traj.json) |
| django__django-11951 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 10 | 1492 | 8.7 | [conversation](trajectories/django__django-11951.md) · [raw](agent/django__django-11951/django__django-11951.traj.json) |
| django__django-11964 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 3 | 122 |  | [conversation](trajectories/django__django-11964.md) · [raw](agent/django__django-11964/django__django-11964.traj.json) |
| django__django-11999 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 13 | 2595 | 19.0 | [conversation](trajectories/django__django-11999.md) · [raw](agent/django__django-11999/django__django-11999.traj.json) |
| django__django-12039 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 10 | 2628 | 17.5 | [conversation](trajectories/django__django-12039.md) · [raw](agent/django__django-12039/django__django-12039.traj.json) |
| django__django-12050 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 5 | 363 | 1.9 | [conversation](trajectories/django__django-12050.md) · [raw](agent/django__django-12050/django__django-12050.traj.json) |
| django__django-12143 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 12 | 2459 | 14.6 | [conversation](trajectories/django__django-12143.md) · [raw](agent/django__django-12143/django__django-12143.traj.json) |
| django__django-12155 | 15 min - 1 hour | resolved | 21 | 5889 | 52.4 | [conversation](trajectories/django__django-12155.md) · [raw](agent/django__django-12155/django__django-12155.traj.json) · [test output](logs/run_evaluation/20261209-110852/hosted_vllm__gpt-oss-20b/django__django-12155/test_output.txt) · [grade](logs/run_evaluation/20261209-110852/hosted_vllm__gpt-oss-20b/django__django-12155/report.json) |
| django__django-12193 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 3 | 266 |  | [conversation](trajectories/django__django-12193.md) · [raw](agent/django__django-12193/django__django-12193.traj.json) |
| django__django-12209 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 8 | 1810 | 7.0 | [conversation](trajectories/django__django-12209.md) · [raw](agent/django__django-12209/django__django-12209.traj.json) |
| django__django-12262 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 5 | 331 | 2.2 | [conversation](trajectories/django__django-12262.md) · [raw](agent/django__django-12262/django__django-12262.traj.json) |
| django__django-12273 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 6 | 2822 | 1.8 | [conversation](trajectories/django__django-12273.md) · [raw](agent/django__django-12273/django__django-12273.traj.json) |
| django__django-12276 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 6 | 1016 | 5.7 | [conversation](trajectories/django__django-12276.md) · [raw](agent/django__django-12276/django__django-12276.traj.json) |
| django__django-12304 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 6 | 617 | 3.5 | [conversation](trajectories/django__django-12304.md) · [raw](agent/django__django-12304/django__django-12304.traj.json) |
| django__django-12308 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 11 | 1962 | 15.6 | [conversation](trajectories/django__django-12308.md) · [raw](agent/django__django-12308/django__django-12308.traj.json) |
| django__django-12325 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 5 | 989 | 1.1 | [conversation](trajectories/django__django-12325.md) · [raw](agent/django__django-12325/django__django-12325.traj.json) |
| django__django-12406 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 5 | 819 | 2.0 | [conversation](trajectories/django__django-12406.md) · [raw](agent/django__django-12406/django__django-12406.traj.json) |
| django__django-12708 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 5 | 441 | 1.8 | [conversation](trajectories/django__django-12708.md) · [raw](agent/django__django-12708/django__django-12708.traj.json) |
| django__django-12713 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 5 | 1302 | 4.2 | [conversation](trajectories/django__django-12713.md) · [raw](agent/django__django-12713/django__django-12713.traj.json) |
| django__django-12774 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 5 | 452 | 2.3 | [conversation](trajectories/django__django-12774.md) · [raw](agent/django__django-12774/django__django-12774.traj.json) |
| django__django-9296 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 5 | 322 | 1.9 | [conversation](trajectories/django__django-9296.md) · [raw](agent/django__django-9296/django__django-9296.traj.json) |
| sphinx-doc__sphinx-10323 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 6 | 1243 | 7.2 | [conversation](trajectories/sphinx-doc__sphinx-10323.md) · [raw](agent/sphinx-doc__sphinx-10323/sphinx-doc__sphinx-10323.traj.json) |
| sphinx-doc__sphinx-10435 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 3 | 545 |  | [conversation](trajectories/sphinx-doc__sphinx-10435.md) · [raw](agent/sphinx-doc__sphinx-10435/sphinx-doc__sphinx-10435.traj.json) |
| sphinx-doc__sphinx-10466 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 5 | 442 | 1.0 | [conversation](trajectories/sphinx-doc__sphinx-10466.md) · [raw](agent/sphinx-doc__sphinx-10466/sphinx-doc__sphinx-10466.traj.json) |
| sphinx-doc__sphinx-10673 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 3 | 785 |  | [conversation](trajectories/sphinx-doc__sphinx-10673.md) · [raw](agent/sphinx-doc__sphinx-10673/sphinx-doc__sphinx-10673.traj.json) |
| sphinx-doc__sphinx-11510 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 3 | 1624 |  | [conversation](trajectories/sphinx-doc__sphinx-11510.md) · [raw](agent/sphinx-doc__sphinx-11510/sphinx-doc__sphinx-11510.traj.json) |
| sphinx-doc__sphinx-7590 | >4 hours | no patch (agent stopped: RepeatedFormatError) | 3 | 253 |  | [conversation](trajectories/sphinx-doc__sphinx-7590.md) · [raw](agent/sphinx-doc__sphinx-7590/sphinx-doc__sphinx-7590.traj.json) |
| sphinx-doc__sphinx-7748 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 6 | 440 | 1.8 | [conversation](trajectories/sphinx-doc__sphinx-7748.md) · [raw](agent/sphinx-doc__sphinx-7748/sphinx-doc__sphinx-7748.traj.json) |
| sphinx-doc__sphinx-7757 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 5 | 512 | 3.1 | [conversation](trajectories/sphinx-doc__sphinx-7757.md) · [raw](agent/sphinx-doc__sphinx-7757/sphinx-doc__sphinx-7757.traj.json) |
| sphinx-doc__sphinx-7985 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 5 | 437 | 2.4 | [conversation](trajectories/sphinx-doc__sphinx-7985.md) · [raw](agent/sphinx-doc__sphinx-7985/sphinx-doc__sphinx-7985.traj.json) |
| sphinx-doc__sphinx-8035 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 8 | 1688 | 4.1 | [conversation](trajectories/sphinx-doc__sphinx-8035.md) · [raw](agent/sphinx-doc__sphinx-8035/sphinx-doc__sphinx-8035.traj.json) |
| sphinx-doc__sphinx-8056 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 3 | 297 |  | [conversation](trajectories/sphinx-doc__sphinx-8056.md) · [raw](agent/sphinx-doc__sphinx-8056/sphinx-doc__sphinx-8056.traj.json) |
| sphinx-doc__sphinx-8265 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 6 | 1860 | 7.7 | [conversation](trajectories/sphinx-doc__sphinx-8265.md) · [raw](agent/sphinx-doc__sphinx-8265/sphinx-doc__sphinx-8265.traj.json) |
| sphinx-doc__sphinx-8269 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 6 | 1027 | 6.8 | [conversation](trajectories/sphinx-doc__sphinx-8269.md) · [raw](agent/sphinx-doc__sphinx-8269/sphinx-doc__sphinx-8269.traj.json) |
| sphinx-doc__sphinx-8475 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 8 | 1456 | 8.5 | [conversation](trajectories/sphinx-doc__sphinx-8475.md) · [raw](agent/sphinx-doc__sphinx-8475/sphinx-doc__sphinx-8475.traj.json) |
| sphinx-doc__sphinx-8548 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 5 | 364 | 1.7 | [conversation](trajectories/sphinx-doc__sphinx-8548.md) · [raw](agent/sphinx-doc__sphinx-8548/sphinx-doc__sphinx-8548.traj.json) |
| sphinx-doc__sphinx-8551 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 6 | 546 | 2.4 | [conversation](trajectories/sphinx-doc__sphinx-8551.md) · [raw](agent/sphinx-doc__sphinx-8551/sphinx-doc__sphinx-8551.traj.json) |
| sphinx-doc__sphinx-8638 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 6 | 794 | 2.4 | [conversation](trajectories/sphinx-doc__sphinx-8638.md) · [raw](agent/sphinx-doc__sphinx-8638/sphinx-doc__sphinx-8638.traj.json) |
| sphinx-doc__sphinx-8721 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 5 | 574 | 1.8 | [conversation](trajectories/sphinx-doc__sphinx-8721.md) · [raw](agent/sphinx-doc__sphinx-8721/sphinx-doc__sphinx-8721.traj.json) |
| sphinx-doc__sphinx-9229 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 5 | 506 | 2.0 | [conversation](trajectories/sphinx-doc__sphinx-9229.md) · [raw](agent/sphinx-doc__sphinx-9229/sphinx-doc__sphinx-9229.traj.json) |
| sphinx-doc__sphinx-9230 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 5 | 387 | 1.4 | [conversation](trajectories/sphinx-doc__sphinx-9230.md) · [raw](agent/sphinx-doc__sphinx-9230/sphinx-doc__sphinx-9230.traj.json) |
| sphinx-doc__sphinx-9281 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 6 | 1344 | 2.5 | [conversation](trajectories/sphinx-doc__sphinx-9281.md) · [raw](agent/sphinx-doc__sphinx-9281/sphinx-doc__sphinx-9281.traj.json) |
| sphinx-doc__sphinx-9320 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 5 | 448 | 2.1 | [conversation](trajectories/sphinx-doc__sphinx-9320.md) · [raw](agent/sphinx-doc__sphinx-9320/sphinx-doc__sphinx-9320.traj.json) |
| sphinx-doc__sphinx-9367 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 5 | 556 | 2.2 | [conversation](trajectories/sphinx-doc__sphinx-9367.md) · [raw](agent/sphinx-doc__sphinx-9367/sphinx-doc__sphinx-9367.traj.json) |
| sphinx-doc__sphinx-9461 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 6 | 638 | 2.3 | [conversation](trajectories/sphinx-doc__sphinx-9461.md) · [raw](agent/sphinx-doc__sphinx-9461/sphinx-doc__sphinx-9461.traj.json) |
| sphinx-doc__sphinx-9698 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 5 | 424 | 2.0 | [conversation](trajectories/sphinx-doc__sphinx-9698.md) · [raw](agent/sphinx-doc__sphinx-9698/sphinx-doc__sphinx-9698.traj.json) |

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
