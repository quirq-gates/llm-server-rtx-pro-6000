# qwen4-35b-a3b benchmark run 20261207-212702

Started 2026-12-07T21:27:02Z on NVIDIA RTX PRO 6000 Blackwell Server Edition. Extra request body: `{"reasoning_effort": "none"}`.

How the benchmark works, what each test asks and what every column means: [benchmarks/perf/README.md](../../../README.md).

> This run was made before the runner saved per-request detail. Each step keeps its totals and percentiles, and per request only total time and time queued (`requests/`). The prompts in `prompts/` were rebuilt afterwards from each step's seed (`prompts_for_run.sh`), so they are the ones this run sent; the model's answers were not saved.

## Steps

| Step | Test | Seed | Requests | Failed | Per person tok/s | Total tok/s | First token, median | Files |
|---|---|---|---|---|---|---|---|---|
| users_c001 | users | 1001 | 24 | 0 | 194.7 | 204.5 | 0.039 s | [result](users_c001.json) · [log](users_c001.log) · [prompts](prompts/users_c001.jsonl) · [per request](requests/users_c001.csv) |
| users_c002 | users | 1002 | 24 | 0 | 158.8 | 275.9 | 0.067 s | [result](users_c002.json) · [log](users_c002.log) · [prompts](prompts/users_c002.jsonl) · [per request](requests/users_c002.csv) |
| users_c004 | users | 1003 | 24 | 0 | 114.2 | 390.6 | 0.083 s | [result](users_c004.json) · [log](users_c004.log) · [prompts](prompts/users_c004.jsonl) · [per request](requests/users_c004.csv) |
| users_c008 | users | 1004 | 24 | 0 | 74.6 | 573.7 | 0.119 s | [result](users_c008.json) · [log](users_c008.log) · [prompts](prompts/users_c008.jsonl) · [per request](requests/users_c008.csv) |
| users_c016 | users | 1005 | 48 | 0 | 58.0 | 807.4 | 0.154 s | [result](users_c016.json) · [log](users_c016.log) · [prompts](prompts/users_c016.jsonl) · [per request](requests/users_c016.csv) |
| users_c032 | users | 1006 | 96 | 0 | 43.1 | 1046.5 | 0.194 s | [result](users_c032.json) · [log](users_c032.log) · [prompts](prompts/users_c032.jsonl) · [per request](requests/users_c032.csv) |
| users_c064 | users | 1007 | 192 | 0 | 41.9 | 1446.6 | 2.906 s | [result](users_c064.json) · [log](users_c064.log) · [prompts](prompts/users_c064.jsonl) · [per request](requests/users_c064.csv) |
| users_c128 | users | 1008 | 384 | 0 | 40.2 | 1474.0 | 10.551 s | [result](users_c128.json) · [log](users_c128.log) · [prompts](prompts/users_c128.jsonl) · [per request](requests/users_c128.csv) |
| users_c256 | users | 1009 | 768 | 0 | 39.9 | 1500.9 | 26.649 s | [result](users_c256.json) · [log](users_c256.log) · [prompts](prompts/users_c256.jsonl) · [per request](requests/users_c256.csv) |
| users_c512 | users | 1010 | 1536 | 0 | 40.0 | 1517.0 | 57.822 s | [result](users_c512.json) · [log](users_c512.log) · [prompts](prompts/users_c512.jsonl) · [per request](requests/users_c512.csv) |
| context_0001024 | context | 1011 | 3 | 0 | 144.4 | 144.4 | 0.06 s | [result](context_0001024.json) · [log](context_0001024.log) · [prompts](prompts/context_0001024.jsonl) · [per request](requests/context_0001024.csv) |
| context_0008192 | context | 1012 | 3 | 0 | 118.1 | 118.4 | 0.306 s | [result](context_0008192.json) · [log](context_0008192.log) · [prompts](prompts/context_0008192.jsonl) · [per request](requests/context_0008192.csv) |
| context_0032768 | context | 1013 | 3 | 0 | 264.3 | 91.7 | 1.275 s | [result](context_0032768.json) · [log](context_0032768.log) · [prompts](prompts/context_0032768.jsonl) · [per request](requests/context_0032768.csv) |
| context_0131072 | context | 1014 | 3 | 0 | 225.8 | 39.9 | 5.239 s | [result](context_0131072.json) · [log](context_0131072.log) · [prompts](prompts/context_0131072.jsonl) · [per request](requests/context_0131072.csv) |
| context_0262144 | context | 1015 | 2 | 0 | 218.5 | 20.9 | 11.064 s | [result](context_0262144.json) · [log](context_0262144.log) · [prompts](prompts/context_0262144.jsonl) · [per request](requests/context_0262144.csv) |
| context_0524288 | context | 1016 | 2 | 0 | 302.3 | 10.1 | 24.385 s | [result](context_0524288.json) · [log](context_0524288.log) · [prompts](prompts/context_0524288.jsonl) · [per request](requests/context_0524288.csv) |
| context_1000000 | context | 1017 | 2 | 0 | 206.4 | 4.6 | 54.186 s | [result](context_1000000.json) · [log](context_1000000.log) · [prompts](prompts/context_1000000.jsonl) · [per request](requests/context_1000000.csv) |
| longdocs_c001 | longdocs | 1018 | 4 | 0 | 207.3 | 135.1 | 1.274 s | [result](longdocs_c001.json) · [log](longdocs_c001.log) · [prompts](prompts/longdocs_c001.jsonl) · [per request](requests/longdocs_c001.csv) |
| longdocs_c004 | longdocs | 1019 | 8 | 0 | 80.8 | 232.1 | 1.612 s | [result](longdocs_c004.json) · [log](longdocs_c004.log) · [prompts](prompts/longdocs_c004.jsonl) · [per request](requests/longdocs_c004.csv) |
| longdocs_c016 | longdocs | 1020 | 32 | 0 | 30.1 | 319.0 | 2.921 s | [result](longdocs_c016.json) · [log](longdocs_c016.log) · [prompts](prompts/longdocs_c016.jsonl) · [per request](requests/longdocs_c016.csv) |
| longdocs_c032 | longdocs | 1021 | 64 | 0 | 18.5 | 323.3 | 15.097 s | [result](longdocs_c032.json) · [log](longdocs_c032.log) · [prompts](prompts/longdocs_c032.jsonl) · [per request](requests/longdocs_c032.csv) |
| longdocs_c064 | longdocs | 1022 | 128 | 0 | 17.6 | 337.8 | 61.507 s | [result](longdocs_c064.json) · [log](longdocs_c064.log) · [prompts](prompts/longdocs_c064.jsonl) · [per request](requests/longdocs_c064.csv) |
| longdocs_c128 | longdocs | 1023 | 256 | 0 | 17.5 | 334.1 | 158.899 s | [result](longdocs_c128.json) · [log](longdocs_c128.log) · [prompts](prompts/longdocs_c128.jsonl) · [per request](requests/longdocs_c128.csv) |

Tests: **users**: Real ChatGPT conversations (ShareGPT): many people chatting at once; **context**: One person, one exact-length prompt of random tokens: how prompt length changes the wait; **longdocs**: Many people each sending a 32,768-token document.

## Files

| File | What it holds |
|---|---|
| `meta.json` | model, start time, GPU, vLLM image and the extra request body sent with every chat request |
| `models.json` | the server's `/v1/models` answer at the start: served model name and maximum context |
| `steps.tsv` | one line per step: name, test, seed, start and end time (UTC) and the full `vllm bench serve` command |
| `<step>.json` | the raw `vllm bench serve` result: totals, percentiles, and per-request total and queue times |
| `<step>.log` | what `vllm bench serve` printed for the step |
| `prompts/<step>.jsonl` | the prompts the step sent: full text for ShareGPT steps, a 400-character excerpt for random-token steps |
| `requests/<step>.csv` | one row per request, made from `<step>.json` |
| `answers/<step>.jsonl` | (not saved for this run) |
| `samples.csv` | the server, sampled every second: requests running and waiting, KV-cache use, GPU load, memory and power |
| `summary/*.csv` | one row per step (users, context, longdocs) and the samples with seconds since start (timeline); the dashboard draws these |
