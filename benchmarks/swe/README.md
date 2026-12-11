# Agentic coding benchmark: SWE-bench Verified Mini

Can the model, working alone in a terminal, fix a real bug in a real open-source project well
enough that the project's own tests pass? This measures that, plus how long it takes and how
many tokens it spends.

- [The tasks](#the-tasks)
- [How a task is run](#how-a-task-is-run)
- [How it is graded](#how-it-is-graded)
- [Run it yourself](#run-it-yourself)
- [Runs so far](#runs-so-far)
- [Reading a results folder](#reading-a-results-folder)
- [Things to know](#things-to-know)

## The tasks

50 GitHub issues from [SWE-bench Verified](https://www.swebench.com/), the 500-issue set that
OpenAI's annotators checked by hand to make sure each issue is clear and its tests are fair.
These 50 are [SWE-bench Verified Mini](https://huggingface.co/datasets/MariusHobbhahn/swe-bench-verified-mini),
the subset [HAL](https://hal.cs.princeton.edu/swebench_verified_mini) uses because it needs about
5 GB of Docker images instead of about 130 GB.

[`tasks.csv`](tasks.csv) lists all 50: the issue title, the repo, the date, how long the
annotators thought a human needs, how many tests the fix must make pass and keep passing, and the
size of the real fix.

| | Tasks |
|---|---|
| django/django | 25 |
| sphinx-doc/sphinx | 25 |
| Fix time a human needs: under 15 min | 19 |
| 15 min to 1 hour | 23 |
| 1 to 4 hours | 7 |
| over 4 hours | 1 |

Example: *"AuthenticationForm's username field doesn't set maxlength HTML attribute"*
(`django__django-11790`). The real fix changes 4 lines; 2 tests must start passing and 77 must
keep passing.

The task text and tests are read from the official
[`SWE-bench/SWE-bench_Verified`](https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified)
dataset (`mini_ids.txt` holds the 50 ids). Its issue text is identical to the Mini dataset's, and
its rows also carry the Docker image, test script and log parser the grader needs.

## How a task is run

The agent is [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) 2.4.6, the harness
swebench.com uses for its "bash only" comparison of models. It is about 100 lines: no special
editing tools, no retrieval, just a shell.

1. A container starts from the task's official image (`swebench/sweb.eval.x86_64.<task>`), with
   the project checked out at the commit before the fix, in `/testbed`.
2. The model gets the issue text and the instructions in mini-SWE-agent's stock
   `swebench_backticks.yaml` (in short: find the code, reproduce the bug, fix it, check the fix,
   don't edit tests, then submit `git diff`).
3. Every turn, the model writes its reasoning and exactly one bash command in a
   ` ```mswea_bash_command ` block. The command runs in the container (60 s limit) and its output
   is the next message. Each request carries the whole conversation so far.
4. A reply with zero or two commands is rejected with a format error and counts as a step.
5. The task ends when the model submits its patch, or after 250 steps.

The container has **no network** (`docker run --network none`). Without that, Qwen4 reached the
network in 33 of the 50 tasks, often to download the real fix from GitHub or a newer release; it still tries to, and now gets "could not resolve
host". Everything the tasks need is already installed in the images. The git history in the images
we checked ends at the task's commit (squashed into one commit, no later commits or tags).

This is **text mode**: the model never uses the API's tool-calling format, so every model is
judged on the same thing whatever tool-call parser its vLLM server has.

Up to 8 tasks run at once (`WORKERS`), all against the one vLLM server on port 8000.

## How it is graded

The official SWE-bench grader (`swebench` 5.0.2) takes each submitted patch, applies it to a
fresh container of the same image, adds the tests that came with the real fix, and runs them.

- **Resolved** means every `FAIL_TO_PASS` test now passes (the bug is fixed) and every
  `PASS_TO_PASS` test still passes (nothing else broke).
- Otherwise the task is: *tests failed* (with how many of each kind failed), *patch failed to
  apply*, or *no patch* (the agent ran out of steps or stopped).

The tests the grader adds are never shown to the agent.

## Run it yourself

```bash
cd benchmarks/swe
python3 -m venv .venv && .venv/bin/pip install "mini-swe-agent==2.4.6" "swebench==5.0.2"
# start the model's server on 127.0.0.1:8000 (services/<model>/compose.yaml), then:
MODEL=gpt-oss-120b EXTRA_BODY='{"reasoning_effort":"medium"}' ./run_swe.sh
SLICE=0:2 WORKERS=1 RUN_LABEL=smoke ./run_swe.sh     # quick check on 2 tasks
```

| Variable | Default | Meaning |
|---|---|---|
| `MODEL` | the model the server lists | served model name; the run stops if the server serves something else |
| `EXTRA_BODY` | `{}` | JSON added to every request, e.g. a reasoning level |
| `WORKERS` | 8 | tasks worked on at once |
| `SLICE` | all 50 | Python slice of `mini_ids.txt`, e.g. `0:2` |
| `STEP_LIMIT` | 250 | most turns per task (swebench.com's bash-only board uses 250) |
| `MAX_TOKENS` | 16384 | most tokens per reply, reasoning included |
| `RUN_LABEL` | none | suffix for the results folder |

The first run pulls the 50 task images. The grader runs right after the agent and
[`summarize.py`](summarize.py) writes the run's README, `results.csv` and readable conversations.

## Runs so far

Each folder has its own `README.md` with the score, a row per task and links to every file.

| Model | Run | Mode | Resolved | Agent time | What the failures were |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | [20261209-003133](results/qwen4-35b-a3b/20261209-003133/) | text | **35 of 50 (70%)** | 43 min | 10 patches failed the tests; 5 tasks ended after 3 badly formatted replies in a row |
| Gemma-4-31B | [20261211-073011](results/gemma-4-31b/20261211-073011/) | text | **27 of 50 (54%)** | 69 min | 15 patches failed the tests, 2 did not apply, 6 no patch; the fewest steps of any model (median 17.5) |
| Inkling-2-Mini (thinking on) | [20261209-230442](results/inkling-2-mini/20261209-230442/) | text | **21 of 50 (42%)** | 127 min | 10 patches failed the tests; 19 no patch, mostly on format (114 rejected replies) |
| Devstral-Small-2-24B | [20261210-040231](results/devstral-small-2-24b/20261210-040231/) | text | **21 of 50 (42%)** | 182 min | mostly real misses: 22 patches failed the tests, 2 did not apply, 4 no patch, 1 not graded |
| Qwen3.5-9B | [20261209-123935](results/qwen3.5-9b/20261209-123935/) | text | **17 of 50 (34%)** | 35 min | mostly real misses: 26 patches failed the tests, 6 did not apply, 1 no patch |
| Qwen3.5-4B | [20261209-155303](results/qwen3.5-4b/20261209-155303/) | text | **17 of 50 (34%)** | 30 min | real misses: 28 patches failed the tests, 2 did not apply, 3 no patch |
| Gemma-4-26B-A4B | [20261209-113113](results/gemma-4-26b-a4b/20261209-113113/) | text | **17 of 50 (34%)** | 63 min | 17 patches failed the tests; 16 tasks ended without a patch, 13 of them on format |
| GLM-4.7-Flash (thinking on) | [20261210-110257](results/glm-4.7-flash/20261210-110257/) | text | **15 of 50 (30%)** | 228 min | mostly real misses: 27 patches failed the tests, 4 did not apply, 4 no patch |
| Qwen3.6-35B-A3B-FP8 | [20261209-111450](results/qwen3.6-35b-a3b-fp8/20261209-111450/) | text | **14 of 50 (28%)** | 12 min | 29 tasks ended without a patch, all on format: it often writes ` ```bash ` instead of ` ```mswea_bash_command ` |
| gpt-oss-120b | [20261209-102656](results/gpt-oss-120b/20261209-102656/) | text | **12 of 50 (24%)** | 39 min | 30 without a patch, 27 of them on format: several commands per reply, literal `\n` instead of line breaks |
| Nemotron-3.5-Lightning-30B-A3B (thinking on) | [20261210-225430](results/nemotron-3.5-lightning-30b-a3b/20261210-225430/) | text | **9 of 50 (18%)** | 70 min | 18 patches failed the tests, 11 did not apply, 12 no patch |
| Gemma-4-12B | [20261210-194530](results/gemma-4-12b/20261210-194530/) | text | **6 of 50 (12%)** | 115 min | 21 no patch (219 rejected replies, the most of any model), 15 failed the tests, 8 did not apply |
| Nemotron-3.5-Bolt-E4B | [20261210-170322](results/nemotron-3.5-bolt-e4b/20261210-170322/) | text | **5 of 50 (10%)** | 8 min | 17 patches failed the tests, 11 did not apply, 16 no patch, 1 not graded; gives up after a few steps |
| phonellm-mini-alpha-2 | [20261209-151610](results/phonellm-mini-alpha-2/20261209-151610/) | text | **3 of 50 (6%)** | 32 min | 19 patches did not apply, 16 failed the tests, 12 no patch (9 submitted nothing, 2 on format, 1 ran past its context window) |
| Gemma-4-E4B | [20261210-155749](results/gemma-4-e4b/20261210-155749/) | text | **2 of 50 (4%)** | 8 min | 26 no patch (it submits early, median 10.5 steps), 13 failed the tests, 9 did not apply |
| gpt-oss-20b | [20261209-110852](results/gpt-oss-20b/20261209-110852/) | text | **1 of 50 (2%)** | 1 min | 49 without a patch: it answers with its trained tool call (`{"cmd":["bash","-lc",...]}`), which the server puts in the reasoning field, so the reply is empty |

**Most of the spread is format, not coding.** In text mode a task ends after 3 rejected replies in
a row, so a model that does not copy the ` ```mswea_bash_command ` block exactly loses tasks it
never really attempted. Qwen3.5-9B, Qwen3.5-4B and phonellm-mini are the models whose failures are almost all real attempts.
Devstral and GLM-4.7-Flash are the same among the models added on 2026-12-10. Gemma-4-31B, second only to
Qwen4, solves its tasks in the fewest steps (median 17.5) and spent 69 min on all 50 although it is the
slowest model per token here.

**Tool-calling mode for gpt-oss** (`MODE=tools`, a `bash` tool through the API, servers in
[`servers/`](servers/)) failed its 2-task smoke test on both models
([120b](results/gpt-oss-120b/20261209-133247-smoke-tools/), [20b](results/gpt-oss-20b/20261209-133639-smoke-tools/)):
the tool calls work for exploring, but to edit code gpt-oss calls `apply_patch <<'PATCH' *** Begin Patch …`,
the edit tool it was trained with, which does not exist in the container, and its arguments often
end in `"]}` (its trained `{"cmd": [...]}` shape), which is invalid JSON for the `bash` tool.

Earlier runs kept as evidence:

| Model | Run | Result | Why it does not count |
|---|---|---|---|
| Qwen4-35B-A3B | [20261208-235538-invalid-network](results/qwen4-35b-a3b/20261208-235538-invalid-network/) | 48 of 50 | **the task containers had internet access**: in 33 tasks the model reached the network, often to download the real fix |
| Qwen4-35B-A3B | [20261208-234928-smoke](results/qwen4-35b-a3b/20261208-234928-smoke/), [20261209-002751-smoke-nonet](results/qwen4-35b-a3b/20261209-002751-smoke-nonet/) | 1 of 1, 1 of 2 | pipeline smoke tests, before and after blocking the network |

A run counts only if its `meta.json` has `"container_network": "none"` and it covers all 50 tasks.

## Reading a results folder

`results/<model>/<run>/`:

| File | What it holds |
|---|---|
| `README.md` | the score, by difficulty and repo, and a row per task with links to everything below |
| `results.csv` | one row per task (columns below) |
| `summary.json` | the totals as numbers |
| `trajectories/<task>.md` | the whole conversation, readable: the issue, then each step's reasoning, command and output, then the patch |
| `agent/<task>/<task>.traj.json` | the same conversation raw, with every API response and its token counts |
| `agent/preds.json` | every submitted patch |
| `logs/run_evaluation/<run>/<model>/<task>/` | the grader's work: `patch.diff`, `eval.sh` (the exact test commands), `test_output.txt`, `report.json` (each test's result) |
| `config.yaml`, `meta.json`, `instance_ids.txt` | the run's exact settings, versions and task list |
| `agent.log`, `grade.log` | console output |

`results.csv` columns:

| Column | Meaning |
|---|---|
| `result` | `resolved`, `tests failed`, `patch failed to apply`, `no patch`, `not run` |
| `detail` | for failures: how many target tests still fail and how many passing tests broke |
| `exit_status` | how the agent stopped: `Submitted`, `LimitsExceeded` (250 steps), `FormatError` (3 bad replies in a row), or an error |
| `steps` | model replies, rejected ones included |
| `format_errors` | replies rejected for not having exactly one command |
| `prompt_tokens`, `output_tokens`, `reasoning_tokens` | summed over all steps; reasoning is part of output |
| `max_context_tokens` | the largest prompt, i.e. how long the conversation got |
| `wall_s` | seconds from the first request to the last reply, with 8 tasks sharing the GPU |
| `patch_lines`, `gold_patch_lines` | lines changed by the model's patch and by the real fix |

## Things to know

- **50 tasks is a small sample.** One task is 2 points. A difference of a few tasks between two
  models is within run-to-run noise; run twice before trusting a gap under about 10 points.
- **Only two projects.** Django and Sphinx are both large Python codebases; the score says
  nothing direct about other languages.
- **The issues are public and from 2017 to 2023**, so models may have seen them or their fixes in
  training. OpenAI's February 2026 audit found this for frontier models, and Epoch AI rates
  SWE-bench Verified as flawed for that reason. Compare models on this set with each other, not
  with fresh real-world work.
- **The harness is deliberately plain.** Real coding agents (Claude Code, Codex, OpenHands) give
  models better tools, so absolute scores here are lower than those products would get. What
  this compares is the model.
- **Time depends on how many tasks share the GPU**: with 8 at once each task gets a share of the
  server. `agent_seconds` (whole run) is the number to compare between models.
