# qwen3.5-4b benchmark run 20261208-090214

Started 2026-12-08T09:02:14Z on NVIDIA RTX PRO 6000 Blackwell Server Edition, vLLM image `vllm/vllm-openai:latest`. Extra request body: `{"chat_template_kwargs": {"enable_thinking": false}}`.

How the benchmark works, what each test asks and what every column means: [benchmarks/perf/README.md](../../../README.md).

## Steps

| Step | Test | Seed | Requests | Failed | Per person tok/s | Total tok/s | First token, median | Files |
|---|---|---|---|---|---|---|---|---|
| users_c001 | users | 1001 | 24 | 0 | 145.1 | 144.0 | 0.015 s | [result](users_c001.json) · [log](users_c001.log) · [prompts](prompts/users_c001.jsonl) · [per request](requests/users_c001.csv) · [answers](answers/users_c001.jsonl) |
| users_c002 | users | 1002 | 24 | 0 | 140.3 | 255.6 | 0.026 s | [result](users_c002.json) · [log](users_c002.log) · [prompts](prompts/users_c002.jsonl) · [per request](requests/users_c002.csv) · [answers](answers/users_c002.jsonl) |
| users_c004 | users | 1003 | 24 | 0 | 135.4 | 459.4 | 0.029 s | [result](users_c004.json) · [log](users_c004.log) · [prompts](prompts/users_c004.jsonl) · [per request](requests/users_c004.csv) · [answers](answers/users_c004.jsonl) |
| users_c008 | users | 1004 | 24 | 0 | 128.0 | 830.4 | 0.038 s | [result](users_c008.json) · [log](users_c008.log) · [prompts](prompts/users_c008.jsonl) · [per request](requests/users_c008.csv) · [answers](answers/users_c008.jsonl) |
| users_c016 | users | 1005 | 48 | 0 | 112.9 | 1315.0 | 0.041 s | [result](users_c016.json) · [log](users_c016.log) · [prompts](prompts/users_c016.jsonl) · [per request](requests/users_c016.csv) · [answers](answers/users_c016.jsonl) |
| users_c032 | users | 1006 | 96 | 0 | 91.3 | 1861.3 | 0.048 s | [result](users_c032.json) · [log](users_c032.log) · [prompts](prompts/users_c032.jsonl) · [per request](requests/users_c032.csv) · [answers](answers/users_c032.jsonl) |
| users_c064 | users | 1007 | 192 | 0 | 70.6 | 3320.7 | 0.053 s | [result](users_c064.json) · [log](users_c064.log) · [prompts](prompts/users_c064.jsonl) · [per request](requests/users_c064.csv) · [answers](answers/users_c064.jsonl) |
| users_c1024 | users | 1011 | 3072 | 0 | 6.8 | 6115.1 | 3.409 s | [result](users_c1024.json) · [log](users_c1024.log) · [prompts](prompts/users_c1024.jsonl) · [per request](requests/users_c1024.csv) · [answers](answers/users_c1024.jsonl) |
| users_c128 | users | 1008 | 384 | 0 | 45.4 | 4284.1 | 0.085 s | [result](users_c128.json) · [log](users_c128.log) · [prompts](prompts/users_c128.jsonl) · [per request](requests/users_c128.csv) · [answers](answers/users_c128.jsonl) |
| users_c2048 | users | 1012 | 6144 | 0 | 6.7 | 5995.8 | 36.41 s | [result](users_c2048.json) · [log](users_c2048.log) · [prompts](prompts/users_c2048.jsonl) · [per request](requests/users_c2048.csv) · [answers](answers/users_c2048.jsonl) |
| users_c256 | users | 1009 | 768 | 0 | 25.6 | 5384.3 | 0.147 s | [result](users_c256.json) · [log](users_c256.log) · [prompts](prompts/users_c256.jsonl) · [per request](requests/users_c256.csv) · [answers](answers/users_c256.jsonl) |
| users_c512 | users | 1010 | 1536 | 0 | 13.0 | 6120.4 | 0.271 s | [result](users_c512.json) · [log](users_c512.log) · [prompts](prompts/users_c512.jsonl) · [per request](requests/users_c512.csv) · [answers](answers/users_c512.jsonl) |
| context_0001024 | context | 1013 | 3 | 0 | 145.6 | 143.1 | 0.038 s | [result](context_0001024.json) · [log](context_0001024.log) · [prompts](prompts/context_0001024.jsonl) · [per request](requests/context_0001024.csv) · [answers](answers/context_0001024.jsonl) |
| context_0008192 | context | 1014 | 3 | 0 | 141.0 | 126.2 | 0.222 s | [result](context_0008192.json) · [log](context_0008192.log) · [prompts](prompts/context_0008192.jsonl) · [per request](requests/context_0008192.csv) · [answers](answers/context_0008192.jsonl) |
| context_0032768 | context | 1015 | 3 | 0 | 131.7 | 85.6 | 1.056 s | [result](context_0032768.json) · [log](context_0032768.log) · [prompts](prompts/context_0032768.jsonl) · [per request](requests/context_0032768.csv) · [answers](answers/context_0032768.jsonl) |
| context_0131072 | context | 1016 | 3 | 0 | 103.9 | 27.2 | 6.978 s | [result](context_0131072.json) · [log](context_0131072.log) · [prompts](prompts/context_0131072.jsonl) · [per request](requests/context_0131072.csv) · [answers](answers/context_0131072.jsonl) |
| context_0261888 | context | 1017 | 3 | 0 | 82.0 | 10.5 | 21.306 s | [result](context_0261888.json) · [log](context_0261888.log) · [prompts](prompts/context_0261888.jsonl) · [per request](requests/context_0261888.csv) · [answers](answers/context_0261888.jsonl) |
| longdocs_c001 | longdocs | 1018 | 4 | 0 | 132.5 | 103.8 | 1.075 s | [result](longdocs_c001.json) · [log](longdocs_c001.log) · [prompts](prompts/longdocs_c001.jsonl) · [per request](requests/longdocs_c001.csv) · [answers](answers/longdocs_c001.jsonl) |
| longdocs_c004 | longdocs | 1019 | 8 | 0 | 79.5 | 223.8 | 2.689 s | [result](longdocs_c004.json) · [log](longdocs_c004.log) · [prompts](prompts/longdocs_c004.jsonl) · [per request](requests/longdocs_c004.csv) · [answers](answers/longdocs_c004.jsonl) |
| longdocs_c016 | longdocs | 1020 | 32 | 0 | 22.4 | 314.1 | 2.939 s | [result](longdocs_c016.json) · [log](longdocs_c016.log) · [prompts](prompts/longdocs_c016.jsonl) · [per request](requests/longdocs_c016.csv) · [answers](answers/longdocs_c016.jsonl) |
| longdocs_c032 | longdocs | 1021 | 64 | 0 | 11.3 | 329.2 | 2.656 s | [result](longdocs_c032.json) · [log](longdocs_c032.log) · [prompts](prompts/longdocs_c032.jsonl) · [per request](requests/longdocs_c032.csv) · [answers](answers/longdocs_c032.jsonl) |
| longdocs_c064 | longdocs | 1022 | 128 | 0 | 5.4 | 305.8 | 4.108 s | [result](longdocs_c064.json) · [log](longdocs_c064.log) · [prompts](prompts/longdocs_c064.jsonl) · [per request](requests/longdocs_c064.csv) · [answers](answers/longdocs_c064.jsonl) |
| longdocs_c128 | longdocs | 1023 | 256 | 0 | 4.7 | 299.3 | 115.367 s | [result](longdocs_c128.json) · [log](longdocs_c128.log) · [prompts](prompts/longdocs_c128.jsonl) · [per request](requests/longdocs_c128.csv) · [answers](answers/longdocs_c128.jsonl) |
| longdocs_c256 | longdocs | 1024 | 512 | 0 | 4.7 | 296.1 | 338.638 s | [result](longdocs_c256.json) · [log](longdocs_c256.log) · [prompts](prompts/longdocs_c256.jsonl) · [per request](requests/longdocs_c256.csv) · [answers](answers/longdocs_c256.jsonl) |

Tests: **users**: Real ChatGPT conversations (ShareGPT): many people chatting at once; **context**: One person, one exact-length prompt of random tokens: how prompt length changes the wait; **longdocs**: Many people each sending a 32,768-token document.

## Files

| File | What it holds |
|---|---|
| `meta.json` | model, start time, GPU, vLLM image and the extra request body sent with every chat request |
| `models.json` | the server's `/v1/models` answer at the start: served model name and maximum context |
| `steps.tsv` | one line per step: name, test, seed, start and end time (UTC) and the full `vllm bench serve` command |
| `<step>.json` | the raw `vllm bench serve` result: totals, percentiles, and per-request lists (input and output tokens, time to first token, gaps between tokens, total time, answer text, error) |
| `<step>.log` | what `vllm bench serve` printed for the step |
| `prompts/<step>.jsonl` | the prompts the step sent: full text for ShareGPT steps, a 400-character excerpt for random-token steps |
| `requests/<step>.csv` | one row per request, made from `<step>.json` |
| `answers/<step>.jsonl` | one line per request: prompt, answer and token counts |
| `samples.csv` | the server, sampled every second: requests running and waiting, KV-cache use, GPU load, memory and power |
| `summary/*.csv` | one row per step (users, context, longdocs) and the samples with seconds since start (timeline); the dashboard draws these |
| `server-kv-cache.log` | vLLM's startup lines on how its KV cache is laid out, where present |
