# Speed, latency and capacity benchmark

This folder holds the benchmark behind the
[dashboard](https://llm-benchmark-dashboard-roan.vercel.app/) and the
[research topic](https://research.quirq.dev/llm-serving/): the scripts, the instructions to run
them, and every raw result. Each request each test sent is recorded, and from the detailed runs
on, so is the answer that came back.

It measures **speed and capacity, not answer quality**. The questions are real chats and random
text chosen to load the server; nobody grades the answers.

- [What it answers](#what-it-answers)
- [The three tests](#the-three-tests): what is sent, how many, with which seed
- [How a run works](#how-a-run-works): the runner, step by step
- [Run it yourself](#run-it-yourself)
- [Runs so far](#runs-so-far)
- [Reading a results folder](#reading-a-results-folder): every file and column
- [Things to know](#things-to-know)

## What it answers

1. How fast does one person get tokens, and how soon does the answer start?
2. As more people send requests at the same moment, how fast does each one get tokens, how much
   does the server produce in total, and how long do people wait for the first token?
3. How many requests does the server work on at once, and what happens to the rest?
4. How do long prompts (up to the model's limit) change the wait and the writing speed?
5. How many people can each send a long document (32K tokens) at once?

## The three tests

Every step uses its own random seed, counted up from 1001 in run order. A new seed means new
prompts, so no step gets a head start from the server's prefix cache: the worst case, where
every request is new to the server.

### 1. users: many people chatting at once

**Asks:** questions people really asked ChatGPT, from the
[ShareGPT](https://huggingface.co/datasets/anon8231489123/ShareGPT_Vicuna_unfiltered) dataset
(`ShareGPT_V3_unfiltered_cleaned_split.json`), sent to `/v1/chat/completions`.

**How the questions are chosen** (vLLM's `ShareGPTDataset`): the conversations are shuffled with
the step's seed. Each request is the first user message of a conversation, and the first reply in
that conversation sets the answer budget (`max_tokens`). A conversation is skipped if the
question or the reply is under 4 tokens, the question is over 1,024 tokens, or the two together
are over 2,048. On average a question is about 260 tokens and an answer about 200.

**Example questions** (the first four in `prompts/users_c004.jsonl`): "I need to fix the url here:
Rails.application.routes.draw do …", a list of nicknames to continue ("Sure, here are 15 nicknames for
each of the situations …"), help improving a service page about "contract lawyer", and a planning note
about a cloud security service. They are real, messy user messages, so they include code, pasted
documents and half-finished conversations.

| Step | People sending at once | Requests in total | Seed |
|---|---|---|---|
| users_c001 | 1 | 24 | 1001 |
| users_c002 | 2 | 24 | 1002 |
| users_c004 | 4 | 24 | 1003 |
| users_c008 | 8 | 24 | 1004 |
| users_c016 | 16 | 48 | 1005 |
| users_c032 | 32 | 96 | 1006 |
| users_c064 | 64 | 192 | 1007 |
| users_c128 | 128 | 384 | 1008 |
| users_c256 | 256 | 768 | 1009 |
| users_c512 | 512 | 1,536 | 1010 |

"People sending at once" is `--max-concurrency`: that many requests are kept in flight, and a new
one starts the moment one finishes, with no pause (`--request-rate inf`). Each step sends three
requests per person, and at least 24.

### 2. context: one person, longer and longer prompts

**Asks:** one prompt of exactly N tokens of random text, then 256 tokens of answer, sent to
`/v1/completions` (no chat template) with `ignore_eos`, so the model always writes all 256.
Random tokens are used because no real text comes in exact lengths up to a million tokens. The
prompts are meaningless: `prompts/context_*.jsonl` keeps a 400-character excerpt of each.

| Prompt tokens | Requests | Seed (Qwen4 / gpt-oss) |
|---|---|---|
| 1,024 | 3 | 1011 / 1011 |
| 8,192 | 3 | 1012 / 1012 |
| 32,768 | 3 | 1013 / 1013 |
| 131,072 (gpt-oss: 130,816) | 3 | 1014 / 1014 |
| 262,144 | 2 | 1015 / – |
| 524,288 | 2 | 1016 / – |
| 1,000,000 | 2 | 1017 / – |

gpt-oss-120b accepts at most 131,072 tokens including the answer, so its last step is
130,816 + 256 and the longer steps are skipped (`CTX_LENS_OVERRIDE`).

### 3. longdocs: many people each sending a long document

**Asks:** prompts of exactly 32,768 random tokens, 512 tokens of answer each, to
`/v1/completions` with `ignore_eos`.

| Step | People sending at once | Requests | Seed (Qwen4 / gpt-oss) |
|---|---|---|---|
| longdocs_c001 | 1 | 4 | 1018 / 1015 |
| longdocs_c004 | 4 | 8 | 1019 / 1016 |
| longdocs_c016 | 16 | 32 | 1020 / 1017 |
| longdocs_c032 | 32 | 64 | 1021 / 1018 |
| longdocs_c064 | 64 | 128 | 1022 / 1019 |
| longdocs_c128 | 128 | 256 | 1023 / 1020 |

## How a run works

[`run_perf.sh`](run_perf.sh) runs against the vLLM server on `127.0.0.1:8000` and writes a new
folder `results/<model>/<UTC timestamp>/`:

1. Checks the server is healthy, and saves `meta.json` and the server's `/v1/models` answer.
2. Starts a **sampler** that, once a second for the whole run, reads the server's `/metrics`
   (requests running, requests waiting, KV-cache use) and `nvidia-smi` (GPU load, memory, power)
   into `samples.csv`, tagged with the step that is running.
3. For every step, in the order of the tables above:
   1. **Writes the step's prompts** with [`dump_prompts.py`](dump_prompts.py). It runs vLLM's own
      sampling code in the same image, with the same arguments and seed, so the file holds the
      requests the step is about to send. This is not timed.
   2. **Runs the step** with `vllm bench serve` in the same vLLM image as the server, with
      `--save-result --save-detailed`, which keeps every request's token counts, time to first
      token, gaps between tokens, total time, answer and any error.
   3. Logs the step's name, seed, start and end time and its **full command** to `steps.tsv`.
   4. Waits 5 seconds so the server is empty before the next step.
4. Stops the sampler.

The command every step runs has this shape (`steps.tsv` has each one in full):

```
vllm bench serve --base-url http://127.0.0.1:8000 --model <served name> --tokenizer <model folder>
  --trust-remote-code --seed <seed>
  <test arguments: see below>
  --percentile-metrics ttft,tpot,itl,e2el --metric-percentiles 50,90,99
  --save-result --save-detailed
```

| Test | Test arguments |
|---|---|
| users | `--backend openai-chat --endpoint /v1/chat/completions --extra-body <EXTRA_BODY> --dataset-name sharegpt --dataset-path ShareGPT_V3_unfiltered_cleaned_split.json --num-prompts <3 × people, at least 24> --max-concurrency <people>` |
| context | `--backend openai --endpoint /v1/completions --dataset-name random --random-input-len <N> --random-output-len 256 --random-range-ratio 0 --ignore-eos --num-prompts <3, or 2 from 262,144> --max-concurrency 1 --num-warmups 0` |
| longdocs | `--backend openai --endpoint /v1/completions --dataset-name random --random-input-len 32768 --random-output-len 512 --random-range-ratio 0 --ignore-eos --num-prompts <2 × people, at least 4> --max-concurrency <people>` |

Then [`analyze.py`](analyze.py) turns the folder into the files people read: the summary CSVs, one
CSV per step with a row per request, the prompts and answers side by side, and the folder's own
`README.md`.

## Run it yourself

Needs Docker with the NVIDIA runtime, the model on disk and the ShareGPT file:

```bash
# the questions for the users test
/data/tools/hf-venv/bin/hf download anon8231489123/ShareGPT_Vicuna_unfiltered \
  ShareGPT_V3_unfiltered_cleaned_split.json --repo-type dataset --local-dir /data/benchmarks/datasets

# start one model (see ../../services/)
docker compose -f services/qwen4-35b-a3b/compose.yaml up -d

benchmarks/perf/run_perf.sh quick      # a 3-minute check: 3 users steps, 2 context, 2 longdocs
benchmarks/perf/run_perf.sh            # the full run, about 30 minutes
python3 benchmarks/perf/analyze.py benchmarks/perf/results/<model>/<timestamp>
```

Settings, as environment variables:

| Variable | Default | Meaning |
|---|---|---|
| `MODEL` | `qwen4-35b-a3b` | the server's served model name |
| `TOKENIZER` | `/data/models/Qwen4-35B-A3B` | the model folder, for counting tokens |
| `IMAGE` | `vllm/vllm-openai:qwen4` | vLLM image the client runs in; use the server's image |
| `EXTRA_BODY` | `{"reasoning_effort":"none"}` | JSON added to every chat request |
| `CTX_LENS_OVERRIDE` | | prompt lengths for the context test, for models with a shorter limit |
| `USERS_OVERRIDE` | | user counts for the users test (default 1 to 512) |
| `LONG_OVERRIDE` | | user counts for the longdocs test (default 1 to 128) |

The client runs with `--ulimit nofile=65536`: every simultaneous user holds a connection, and
Docker's default of 1,024 open files made most requests fail at 1,024 users and above.

gpt-oss-120b, as run here:

```bash
MODEL=gpt-oss-120b TOKENIZER=/data/models/gpt-oss-120b IMAGE=vllm/vllm-openai:latest \
  EXTRA_BODY='{"reasoning_effort":"low"}' CTX_LENS_OVERRIDE="1024 8192 32768 130816" \
  benchmarks/perf/run_perf.sh
```

The smaller models run with `small_models_runs.sh`, one at a time with nothing else on the GPU:
users up to 2,048, long documents up to 256 users, thinking off, each served from
`services/<model>/compose.yaml` with up to 2,048 requests at once (`MAX_SEQS`). `rerun_small.sh`
repeats the two models whose first runs hit the open-file limit.

A few ShareGPT conversations contain API keys and tokens people pasted into chats. Before a run is
published here, `redact_secrets.py` replaces credential-shaped strings in its prompts, answers and
result files with `[REDACTED]`; timings and token counts are those of the original text.
`add_to_dashboard.py` copies a run's summary CSVs and a `meta.json` into the leaderboard repo
(quirq-ai/llm-benchmark-dashboard).

The scripts assume `/data/benchmarks/perf` and `/data/benchmarks/datasets`; change the paths at
the top of `run_perf.sh` for another layout.

## Runs so far

Each folder has its own `README.md` with a table of its steps and links to every file.

| Model | Run | Detail | Notes |
|---|---|---|---|
| Qwen4-35B-A3B | [20261207-212702](results/qwen4-35b-a3b/20261207-212702/) | totals; prompts rebuilt | the run the reports and dashboard use |
| gpt-oss-120b | [20261207-230642](results/gpt-oss-120b/20261207-230642/) | totals; prompts rebuilt | the run the reports and dashboard use |
| gpt-oss-120b | [20261208-004701](results/gpt-oss-120b/20261208-004701/) | **full**: every request's timings and answer | a repeat of the published run with `--save-detailed`; see below |
| Qwen4-35B-A3B | [20261208-013034](results/qwen4-35b-a3b/20261208-013034/) | **full**: every request's timings and answer | a repeat of the published run with `--save-detailed`; see below |
| Qwen3.5-9B | [20261208-035329](results/qwen3.5-9b/20261208-035329/) | **full** | users to 2,048, longdocs to 256, context to 262K |
| gpt-oss-20b | [20261208-050209](results/gpt-oss-20b/20261208-050209/) | **full** | users to 2,048, longdocs to 256, context to 131K (its limit); reasoning effort low |
| gemma-4-26B-A4B | [20261208-054736](results/gemma-4-26b-a4b/20261208-054736/) | **full** | users to 2,048, longdocs to 256, context to 262K; thinking off |
| Qwen3.6-35B-A3B-FP8 | [20261208-070540](results/qwen3.6-35b-a3b-fp8/20261208-070540/) | **full** | users to 2,048, longdocs to 256, context to 262K; thinking off |
| phonellm-mini-alpha-2 | [20261208-081304](results/phonellm-mini-alpha-2/20261208-081304/) | **full** | users to 2,048, longdocs to 256, context to 262K; replaces a first run (20261208-021534, not published) whose 1,024- and 2,048-user steps failed on the client's open-file limit |
| Qwen3.5-4B | [20261208-090214](results/qwen3.5-4b/20261208-090214/) | **full** | users to 2,048, longdocs to 256, context to 262K; replaces a first run (20261208-030141, not published) whose 1,024- and 2,048-user steps failed on the client's open-file limit |

How close the repeats came, comparing total output tokens/s step by step:
gpt-oss-120b stayed within 1% on every step. Qwen4 stayed within 1.5% on every users step and
4.2% on every longdocs step. Its context steps moved more: the first one (8K tokens, 3 requests)
took 5.3 s instead of 6.5 s, 23% faster. Its time to first token didn't change (306 ms in both),
so the difference is in writing speed during a run of only three requests. The published
numbers come from the first runs.

Start with the two **full** runs to read questions next to answers (`answers/`) or to see how long
each request waited and took (`requests/`). The first two runs saved only totals per step and the
end-to-end time of each request, so their `prompts/` were rebuilt afterwards from the same seeds.

## Reading a results folder

| File | What it holds |
|---|---|
| `README.md` | the run's settings, a table of its steps (seed, requests, headline numbers) and links to each step's files |
| `meta.json` | model, start time, GPU, vLLM image, the extra request body |
| `models.json` | the server's `/v1/models` answer: served name and maximum context |
| `steps.tsv` | one line per step: name, test, seed, start and end time (UTC), full command |
| `<step>.json` | the raw `vllm bench serve` result (keys below) |
| `<step>.log` | what `vllm bench serve` printed |
| `prompts/<step>.jsonl` | the prompts: `i`, `prompt` (or `prompt_excerpt`), `prompt_tokens`, `max_output_tokens` |
| `requests/<step>.csv` | one row per request (columns below) |
| `answers/<step>.jsonl` | one line per request: `i`, `prompt`, `input_tokens`, `output_tokens`, `answer`, `error` (detailed runs) |
| `samples.csv` | the server once a second: `time` (Unix), `phase` (step), `running`, `waiting`, `kv_cache_usage` (0–1), `gpu_util` (%), `gpu_mem_mib`, `gpu_power_w` |
| `summary/users.csv`, `longdocs.csv`, `context.csv` | one row per step (columns below); the dashboard draws these |
| `summary/timeline.csv` | `samples.csv` with seconds since start and the cache in % |
| `server-kv-cache.log` | vLLM's startup lines on its KV-cache layout (block size, number of blocks, cache size in tokens) |

**`requests/<step>.csv`**, one row per request, in the order the requests were sent:

| Column | Meaning |
|---|---|
| `i` | request number; the same `i` as in `prompts/` and `answers/` |
| `input_tokens` | prompt tokens as the server counted them (chat requests include the chat template) |
| `output_tokens` | tokens the model wrote |
| `ttft_s` | time to first token: from sending to the first token, including any wait in line |
| `writing_tok_s` | writing speed once started: (output tokens − 1) ÷ (total time − time to first token) |
| `itl_median_ms`, `itl_max_ms` | the typical and longest gap between two tokens |
| `total_s` | from sending the request to the last token |
| `queued_s` | time the client held the request before sending it (near 0: the client never throttles) |
| `error` | the error message, empty when the request succeeded |

Runs made before per-request detail was saved have only `i`, `total_s` and `queued_s`.

**`summary/users.csv`, `longdocs.csv`, `context.csv`**, one row per step:

| Column | Meaning |
|---|---|
| `users` / `prompt_tokens` | people sending at once / prompt length of the step |
| `completed`, `failed` | requests that finished / failed |
| `duration_s`, `requests_per_s` | how long the step took; finished requests per second |
| `total_output_tok_s` | tokens written per second, all requests together |
| `per_user_tok_s_p50` | the speed a typical person sees: 1000 ÷ median time per output token (ms) |
| `per_user_tok_s_p90_slowest` | the same for the slowest 10% of requests (from the 90th-percentile time per token) |
| `ttft_s_p50`, `_p90`, `_p99` | time to first token: median, slowest 10%, slowest 1% |
| `tpot_ms_p50`, `_p90` | time per output token after the first, in ms |
| `e2e_s_p50`, `_p90` | time for the whole answer |
| `avg_input_tok`, `avg_output_tok` | average tokens in and out per request |
| `spec_accept_len` | speculative decoding: tokens kept per step on average (0 when not used) |
| `peak_running`, `peak_waiting` | the most requests the server ran at once / held waiting during the step (from `samples.csv`) |
| `peak_kv_cache_pct` | the fullest the KV cache got during the step |
| `peak_gpu_power_w` | the highest GPU power during the step |
| `prefill_tok_s` (context only) | prompt reading speed: prompt tokens ÷ median time to first token |

**`<step>.json`** (vLLM's own format): run settings (`num_prompts`, `max_concurrency`,
`request_rate`), totals (`completed`, `failed`, `total_input_tokens`, `total_output_tokens`,
`duration`, `output_throughput`), `mean_`/`median_`/`std_`/`p50_`/`p90_`/`p99_` of `ttft_ms`,
`tpot_ms`, `itl_ms` and `e2el_ms`, and per-request lists: `latencies` and `queue_times` always;
`input_lens`, `output_lens`, `ttfts`, `itls` (every gap between tokens), `start_times`,
`generated_texts` and `errors` in detailed runs.

## Things to know

- **ShareGPT answers stop early on purpose.** Each answer is capped at the length of the reply in
  the original conversation, so many end mid-sentence. The cap keeps the amount of writing the
  same across models; it is not a model fault.
- **gpt-oss-120b's reasoning is not in `answers/`.** Reasoning cannot be switched off (effort was
  `low`); its reasoning tokens count toward `output_tokens`, but only the final answer text is
  saved.
- **Random-token prompts are saved as excerpts.** They are up to a million tokens of meaningless
  text and can be rebuilt from their seed. vLLM also trims or pads each one against the server's
  tokenizer to the exact length just before sending, so an excerpt can differ from what was sent
  by a few tokens at the edges.
- **Prompts of runs made before 2026-12-08 were rebuilt afterwards** with
  [`prompts_for_run.sh`](prompts_for_run.sh), from each step's seed and arguments in the same
  vLLM image. For the ShareGPT steps they are exact: the rebuilt token counts add up to the run's
  totals once the chat template is included: exactly 67 more tokens per request on gpt-oss-120b
  and 23 on Qwen4, on all ten users steps of both runs.
- **Answers are generated with the server's default sampling**, so they vary from run to run;
  speed is what is compared.
- **Single runs.** Each step ran once per run; the numbers carry the usual run-to-run noise.
