# gpt-oss-120b benchmark run 20261207-230642

Started 2026-12-07T23:06:42Z on NVIDIA RTX PRO 6000 Blackwell Server Edition. Extra request body: `{"reasoning_effort": "low"}`.

How the benchmark works, what each test asks and what every column means: [benchmarks/perf/README.md](../../../README.md).

> This run was made before the runner saved per-request detail. Each step keeps its totals and percentiles, and per request only total time and time queued (`requests/`). The prompts in `prompts/` were rebuilt afterwards from each step's seed (`prompts_for_run.sh`), so they are the ones this run sent; the model's answers were not saved.

## Steps

| Step | Test | Seed | Requests | Failed | Per person tok/s | Total tok/s | First token, median | Files |
|---|---|---|---|---|---|---|---|---|
| users_c001 | users | 1001 | 24 | 0 | 184.2 | 178.6 | 0.042 s | [result](users_c001.json) · [log](users_c001.log) · [prompts](prompts/users_c001.jsonl) · [per request](requests/users_c001.csv) |
| users_c002 | users | 1002 | 24 | 0 | 136.5 | 249.0 | 0.067 s | [result](users_c002.json) · [log](users_c002.log) · [prompts](prompts/users_c002.jsonl) · [per request](requests/users_c002.csv) |
| users_c004 | users | 1003 | 24 | 0 | 103.2 | 364.2 | 0.087 s | [result](users_c004.json) · [log](users_c004.log) · [prompts](prompts/users_c004.jsonl) · [per request](requests/users_c004.csv) |
| users_c008 | users | 1004 | 24 | 0 | 80.1 | 492.6 | 0.106 s | [result](users_c008.json) · [log](users_c008.log) · [prompts](prompts/users_c008.jsonl) · [per request](requests/users_c008.csv) |
| users_c016 | users | 1005 | 48 | 0 | 55.2 | 718.9 | 0.141 s | [result](users_c016.json) · [log](users_c016.log) · [prompts](prompts/users_c016.jsonl) · [per request](requests/users_c016.csv) |
| users_c032 | users | 1006 | 96 | 0 | 40.3 | 772.2 | 0.188 s | [result](users_c032.json) · [log](users_c032.log) · [prompts](prompts/users_c032.jsonl) · [per request](requests/users_c032.csv) |
| users_c064 | users | 1007 | 192 | 0 | 31.4 | 1373.7 | 0.226 s | [result](users_c064.json) · [log](users_c064.log) · [prompts](prompts/users_c064.jsonl) · [per request](requests/users_c064.csv) |
| users_c128 | users | 1008 | 384 | 0 | 24.5 | 2042.8 | 0.29 s | [result](users_c128.json) · [log](users_c128.log) · [prompts](prompts/users_c128.jsonl) · [per request](requests/users_c128.csv) |
| users_c256 | users | 1009 | 768 | 0 | 19.1 | 3051.3 | 0.379 s | [result](users_c256.json) · [log](users_c256.log) · [prompts](prompts/users_c256.jsonl) · [per request](requests/users_c256.csv) |
| users_c512 | users | 1010 | 1536 | 0 | 14.3 | 4483.3 | 0.503 s | [result](users_c512.json) · [log](users_c512.log) · [prompts](prompts/users_c512.jsonl) · [per request](requests/users_c512.csv) |
| context_0001024 | context | 1011 | 3 | 0 | 183.7 | 176.5 | 0.062 s | [result](context_0001024.json) · [log](context_0001024.log) · [prompts](prompts/context_0001024.jsonl) · [per request](requests/context_0001024.csv) |
| context_0008192 | context | 1012 | 3 | 0 | 176.3 | 142.8 | 0.345 s | [result](context_0008192.json) · [log](context_0008192.log) · [prompts](prompts/context_0008192.jsonl) · [per request](requests/context_0008192.csv) |
| context_0032768 | context | 1013 | 3 | 0 | 158.0 | 76.5 | 1.727 s | [result](context_0032768.json) · [log](context_0032768.log) · [prompts](prompts/context_0032768.jsonl) · [per request](requests/context_0032768.csv) |
| context_0130816 | context | 1014 | 3 | 0 | 112.5 | 17.2 | 12.661 s | [result](context_0130816.json) · [log](context_0130816.log) · [prompts](prompts/context_0130816.jsonl) · [per request](requests/context_0130816.csv) |
| longdocs_c001 | longdocs | 1015 | 4 | 0 | 157.8 | 102.9 | 1.737 s | [result](longdocs_c001.json) · [log](longdocs_c001.log) · [prompts](prompts/longdocs_c001.jsonl) · [per request](requests/longdocs_c001.csv) |
| longdocs_c004 | longdocs | 1016 | 8 | 0 | 57.5 | 157.4 | 4.007 s | [result](longdocs_c004.json) · [log](longdocs_c004.log) · [prompts](prompts/longdocs_c004.jsonl) · [per request](requests/longdocs_c004.csv) |
| longdocs_c016 | longdocs | 1017 | 32 | 0 | 20.0 | 190.7 | 11.744 s | [result](longdocs_c016.json) · [log](longdocs_c016.log) · [prompts](prompts/longdocs_c016.jsonl) · [per request](requests/longdocs_c016.csv) |
| longdocs_c032 | longdocs | 1018 | 64 | 0 | 18.8 | 192.1 | 58.478 s | [result](longdocs_c032.json) · [log](longdocs_c032.log) · [prompts](prompts/longdocs_c032.jsonl) · [per request](requests/longdocs_c032.csv) |
| longdocs_c064 | longdocs | 1019 | 128 | 0 | 18.7 | 192.6 | 133.873 s | [result](longdocs_c064.json) · [log](longdocs_c064.log) · [prompts](prompts/longdocs_c064.jsonl) · [per request](requests/longdocs_c064.csv) |
| longdocs_c128 | longdocs | 1020 | 256 | 0 | 18.7 | 193.1 | 304.299 s | [result](longdocs_c128.json) · [log](longdocs_c128.log) · [prompts](prompts/longdocs_c128.jsonl) · [per request](requests/longdocs_c128.csv) |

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
| `server-kv-cache.log` | vLLM's startup lines on how its KV cache is laid out, where present |
