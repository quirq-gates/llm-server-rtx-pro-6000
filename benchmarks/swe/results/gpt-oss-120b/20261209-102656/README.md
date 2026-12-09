# SWE-bench Verified Mini: gpt-oss-120b, run 20261209-102656

**12 of 50 tasks resolved (24.0%).** Agent time 38 min with 8 tasks at once; grading 1 min.

Started 20261209-102656 UTC on NVIDIA RTX PRO 6000 Blackwell Server Edition, vLLM image `vllm/vllm-openai:latest`. Agent: mini-swe-agent 2.4.6 (swebench_backticks.yaml), text mode, at most 250 steps per task and 16384 tokens per reply. Extra request body: `{"reasoning_effort": "medium"}`. Grader: swebench 5.0.2.

How the benchmark works and what every file means: [the guide](../../../README.md).

## By difficulty

| Difficulty (time a human would need) | Resolved |
|---|---|
| <15 min fix | 7 of 19 |
| 15 min - 1 hour | 5 of 23 |
| 1-4 hours | 0 of 7 |
| >4 hours | 0 of 1 |

| Repo | Resolved |
|---|---|
| django/django | 8 of 25 |
| sphinx-doc/sphinx | 4 of 25 |

Median steps per task: 25.0 (resolved tasks: 39.5). Median time per task: 245.3 s. Median largest prompt: 12108.0 tokens. Replies the harness rejected for bad format: 514.

## Tasks

| Task | Difficulty | Result | Steps | Output tokens | Time (s) | Files |
|---|---|---|---|---|---|---|
| django__django-11790 | 15 min - 1 hour | resolved | 32 | 11636 | 192.8 | [conversation](trajectories/django__django-11790.md) · [raw](agent/django__django-11790/django__django-11790.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-11790/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-11790/report.json) |
| django__django-11815 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 40 | 30448 | 395.8 | [conversation](trajectories/django__django-11815.md) · [raw](agent/django__django-11815/django__django-11815.traj.json) |
| django__django-11848 | 15 min - 1 hour | no patch (the agent finished without submitting a change) | 13 | 6167 | 94.2 | [conversation](trajectories/django__django-11848.md) · [raw](agent/django__django-11848/django__django-11848.traj.json) |
| django__django-11880 | <15 min fix | resolved | 51 | 18191 | 287.5 | [conversation](trajectories/django__django-11880.md) · [raw](agent/django__django-11880/django__django-11880.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-11880/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-11880/report.json) |
| django__django-11885 | 1-4 hours | no patch (the agent finished without submitting a change) | 17 | 9085 | 138.8 | [conversation](trajectories/django__django-11885.md) · [raw](agent/django__django-11885/django__django-11885.traj.json) |
| django__django-11951 | <15 min fix | resolved | 20 | 10273 | 161.1 | [conversation](trajectories/django__django-11951.md) · [raw](agent/django__django-11951/django__django-11951.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-11951/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-11951/report.json) |
| django__django-11964 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 19 | 34083 | 424.8 | [conversation](trajectories/django__django-11964.md) · [raw](agent/django__django-11964/django__django-11964.traj.json) |
| django__django-11999 | 15 min - 1 hour | resolved | 37 | 21325 | 336.7 | [conversation](trajectories/django__django-11999.md) · [raw](agent/django__django-11999/django__django-11999.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-11999/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-11999/report.json) |
| django__django-12039 | 15 min - 1 hour | tests failed (1 target test(s) still fail) | 75 | 34752 | 555.8 | [conversation](trajectories/django__django-12039.md) · [raw](agent/django__django-12039/django__django-12039.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12039/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12039/report.json) |
| django__django-12050 | 15 min - 1 hour | resolved | 51 | 14302 | 235.3 | [conversation](trajectories/django__django-12050.md) · [raw](agent/django__django-12050/django__django-12050.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12050/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12050/report.json) |
| django__django-12143 | 15 min - 1 hour | resolved | 31 | 13022 | 200.0 | [conversation](trajectories/django__django-12143.md) · [raw](agent/django__django-12143/django__django-12143.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12143/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12143/report.json) |
| django__django-12155 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 12 | 2816 | 34.4 | [conversation](trajectories/django__django-12155.md) · [raw](agent/django__django-12155/django__django-12155.traj.json) |
| django__django-12193 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 10 | 12660 | 164.0 | [conversation](trajectories/django__django-12193.md) · [raw](agent/django__django-12193/django__django-12193.traj.json) |
| django__django-12209 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 15 | 9877 | 102.9 | [conversation](trajectories/django__django-12209.md) · [raw](agent/django__django-12209/django__django-12209.traj.json) |
| django__django-12262 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 20 | 10061 | 142.5 | [conversation](trajectories/django__django-12262.md) · [raw](agent/django__django-12262/django__django-12262.traj.json) |
| django__django-12273 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 22 | 30986 | 329.8 | [conversation](trajectories/django__django-12273.md) · [raw](agent/django__django-12273/django__django-12273.traj.json) |
| django__django-12276 | <15 min fix | resolved | 42 | 13787 | 229.5 | [conversation](trajectories/django__django-12276.md) · [raw](agent/django__django-12276/django__django-12276.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12276/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12276/report.json) |
| django__django-12304 | <15 min fix | patch failed to apply | 12 | 5735 | 93.3 | [conversation](trajectories/django__django-12304.md) · [raw](agent/django__django-12304/django__django-12304.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12304/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12304/report.json) |
| django__django-12308 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 50 | 49645 | 750.7 | [conversation](trajectories/django__django-12308.md) · [raw](agent/django__django-12308/django__django-12308.traj.json) |
| django__django-12325 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 68 | 50973 | 755.2 | [conversation](trajectories/django__django-12325.md) · [raw](agent/django__django-12325/django__django-12325.traj.json) |
| django__django-12406 | 15 min - 1 hour | patch failed to apply (git apply rejected the patch) | 34 | 31982 | 498.5 | [conversation](trajectories/django__django-12406.md) · [raw](agent/django__django-12406/django__django-12406.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12406/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12406/report.json) |
| django__django-12708 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 25 | 16649 | 211.6 | [conversation](trajectories/django__django-12708.md) · [raw](agent/django__django-12708/django__django-12708.traj.json) |
| django__django-12713 | 15 min - 1 hour | resolved | 65 | 34173 | 542.6 | [conversation](trajectories/django__django-12713.md) · [raw](agent/django__django-12713/django__django-12713.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12713/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/django__django-12713/report.json) |
| django__django-12774 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 10 | 12898 | 63.4 | [conversation](trajectories/django__django-12774.md) · [raw](agent/django__django-12774/django__django-12774.traj.json) |
| django__django-9296 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 14 | 4982 | 55.4 | [conversation](trajectories/django__django-9296.md) · [raw](agent/django__django-9296/django__django-9296.traj.json) |
| sphinx-doc__sphinx-10323 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 10 | 7840 | 77.9 | [conversation](trajectories/sphinx-doc__sphinx-10323.md) · [raw](agent/sphinx-doc__sphinx-10323/sphinx-doc__sphinx-10323.traj.json) |
| sphinx-doc__sphinx-10435 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 18 | 28949 | 416.7 | [conversation](trajectories/sphinx-doc__sphinx-10435.md) · [raw](agent/sphinx-doc__sphinx-10435/sphinx-doc__sphinx-10435.traj.json) |
| sphinx-doc__sphinx-10466 | 15 min - 1 hour | patch failed to apply (git apply rejected the patch) | 32 | 14825 | 241.7 | [conversation](trajectories/sphinx-doc__sphinx-10466.md) · [raw](agent/sphinx-doc__sphinx-10466/sphinx-doc__sphinx-10466.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-10466/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-10466/report.json) |
| sphinx-doc__sphinx-10673 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 20 | 14156 | 186.9 | [conversation](trajectories/sphinx-doc__sphinx-10673.md) · [raw](agent/sphinx-doc__sphinx-10673/sphinx-doc__sphinx-10673.traj.json) |
| sphinx-doc__sphinx-11510 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 31 | 28323 | 410.1 | [conversation](trajectories/sphinx-doc__sphinx-11510.md) · [raw](agent/sphinx-doc__sphinx-11510/sphinx-doc__sphinx-11510.traj.json) |
| sphinx-doc__sphinx-7590 | >4 hours | no patch (agent stopped: RepeatedFormatError) | 18 | 19128 | 255.9 | [conversation](trajectories/sphinx-doc__sphinx-7590.md) · [raw](agent/sphinx-doc__sphinx-7590/sphinx-doc__sphinx-7590.traj.json) |
| sphinx-doc__sphinx-7748 | 15 min - 1 hour | tests failed (2 target test(s) still fail) | 50 | 47125 | 744.0 | [conversation](trajectories/sphinx-doc__sphinx-7748.md) · [raw](agent/sphinx-doc__sphinx-7748/sphinx-doc__sphinx-7748.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-7748/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-7748/report.json) |
| sphinx-doc__sphinx-7757 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 15 | 11139 | 90.1 | [conversation](trajectories/sphinx-doc__sphinx-7757.md) · [raw](agent/sphinx-doc__sphinx-7757/sphinx-doc__sphinx-7757.traj.json) |
| sphinx-doc__sphinx-7985 | 15 min - 1 hour | tests failed (2 target test(s) still fail; 1 previously passing test(s) broken) | 67 | 50204 | 779.5 | [conversation](trajectories/sphinx-doc__sphinx-7985.md) · [raw](agent/sphinx-doc__sphinx-7985/sphinx-doc__sphinx-7985.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-7985/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-7985/report.json) |
| sphinx-doc__sphinx-8035 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 66 | 58282 | 891.6 | [conversation](trajectories/sphinx-doc__sphinx-8035.md) · [raw](agent/sphinx-doc__sphinx-8035/sphinx-doc__sphinx-8035.traj.json) |
| sphinx-doc__sphinx-8056 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 51 | 50298 | 731.6 | [conversation](trajectories/sphinx-doc__sphinx-8056.md) · [raw](agent/sphinx-doc__sphinx-8056/sphinx-doc__sphinx-8056.traj.json) |
| sphinx-doc__sphinx-8265 | 15 min - 1 hour | no patch (agent stopped: RepeatedFormatError) | 16 | 22859 | 232.6 | [conversation](trajectories/sphinx-doc__sphinx-8265.md) · [raw](agent/sphinx-doc__sphinx-8265/sphinx-doc__sphinx-8265.traj.json) |
| sphinx-doc__sphinx-8269 | <15 min fix | resolved | 23 | 6468 | 107.7 | [conversation](trajectories/sphinx-doc__sphinx-8269.md) · [raw](agent/sphinx-doc__sphinx-8269/sphinx-doc__sphinx-8269.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-8269/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-8269/report.json) |
| sphinx-doc__sphinx-8475 | <15 min fix | resolved | 15 | 4155 | 64.0 | [conversation](trajectories/sphinx-doc__sphinx-8475.md) · [raw](agent/sphinx-doc__sphinx-8475/sphinx-doc__sphinx-8475.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-8475/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-8475/report.json) |
| sphinx-doc__sphinx-8548 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 25 | 36763 | 439.0 | [conversation](trajectories/sphinx-doc__sphinx-8548.md) · [raw](agent/sphinx-doc__sphinx-8548/sphinx-doc__sphinx-8548.traj.json) |
| sphinx-doc__sphinx-8551 | 15 min - 1 hour | tests failed (1 target test(s) still fail; 4 previously passing test(s) broken) | 65 | 67092 | 958.9 | [conversation](trajectories/sphinx-doc__sphinx-8551.md) · [raw](agent/sphinx-doc__sphinx-8551/sphinx-doc__sphinx-8551.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-8551/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-8551/report.json) |
| sphinx-doc__sphinx-8638 | 15 min - 1 hour | no patch (the agent finished without submitting a change) | 17 | 7751 | 119.8 | [conversation](trajectories/sphinx-doc__sphinx-8638.md) · [raw](agent/sphinx-doc__sphinx-8638/sphinx-doc__sphinx-8638.traj.json) |
| sphinx-doc__sphinx-8721 | <15 min fix | resolved | 42 | 18932 | 314.5 | [conversation](trajectories/sphinx-doc__sphinx-8721.md) · [raw](agent/sphinx-doc__sphinx-8721/sphinx-doc__sphinx-8721.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-8721/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-8721/report.json) |
| sphinx-doc__sphinx-9229 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 42 | 44699 | 644.9 | [conversation](trajectories/sphinx-doc__sphinx-9229.md) · [raw](agent/sphinx-doc__sphinx-9229/sphinx-doc__sphinx-9229.traj.json) |
| sphinx-doc__sphinx-9230 | <15 min fix | tests failed (1 target test(s) still fail) | 40 | 21056 | 334.9 | [conversation](trajectories/sphinx-doc__sphinx-9230.md) · [raw](agent/sphinx-doc__sphinx-9230/sphinx-doc__sphinx-9230.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-9230/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-9230/report.json) |
| sphinx-doc__sphinx-9281 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 14 | 12716 | 122.7 | [conversation](trajectories/sphinx-doc__sphinx-9281.md) · [raw](agent/sphinx-doc__sphinx-9281/sphinx-doc__sphinx-9281.traj.json) |
| sphinx-doc__sphinx-9320 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 8 | 5862 | 60.3 | [conversation](trajectories/sphinx-doc__sphinx-9320.md) · [raw](agent/sphinx-doc__sphinx-9320/sphinx-doc__sphinx-9320.traj.json) |
| sphinx-doc__sphinx-9367 | <15 min fix | resolved | 46 | 17836 | 273.7 | [conversation](trajectories/sphinx-doc__sphinx-9367.md) · [raw](agent/sphinx-doc__sphinx-9367/sphinx-doc__sphinx-9367.traj.json) · [test output](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-9367/test_output.txt) · [grade](logs/run_evaluation/20261209-102656/hosted_vllm__gpt-oss-120b/sphinx-doc__sphinx-9367/report.json) |
| sphinx-doc__sphinx-9461 | 1-4 hours | no patch (agent stopped: RepeatedFormatError) | 27 | 27758 | 324.8 | [conversation](trajectories/sphinx-doc__sphinx-9461.md) · [raw](agent/sphinx-doc__sphinx-9461/sphinx-doc__sphinx-9461.traj.json) |
| sphinx-doc__sphinx-9698 | <15 min fix | no patch (agent stopped: RepeatedFormatError) | 19 | 20368 | 249.0 | [conversation](trajectories/sphinx-doc__sphinx-9698.md) · [raw](agent/sphinx-doc__sphinx-9698/sphinx-doc__sphinx-9698.traj.json) |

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
