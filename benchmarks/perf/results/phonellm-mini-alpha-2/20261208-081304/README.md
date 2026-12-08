# phonellm-mini-alpha-2 benchmark run 20261208-081304

Started 2026-12-08T08:13:04Z on NVIDIA RTX PRO 6000 Blackwell Server Edition, vLLM image `vllm/vllm-openai:latest`. Extra request body: `{"chat_template_kwargs": {"enable_thinking": false}}`.

How the benchmark works, what each test asks and what every column means: [benchmarks/perf/README.md](../../../README.md).

## Steps

| Step | Test | Seed | Requests | Failed | Per person tok/s | Total tok/s | First token, median | Files |
|---|---|---|---|---|---|---|---|---|
| users_c001 | users | 1001 | 24 | 0 | 237.2 | 232.7 | 0.023 s | [result](users_c001.json) · [log](users_c001.log) · [prompts](prompts/users_c001.jsonl) · [per request](requests/users_c001.csv) · [answers](answers/users_c001.jsonl) |
| users_c002 | users | 1002 | 24 | 0 | 187.2 | 331.7 | 0.031 s | [result](users_c002.json) · [log](users_c002.log) · [prompts](prompts/users_c002.jsonl) · [per request](requests/users_c002.csv) · [answers](answers/users_c002.jsonl) |
| users_c004 | users | 1003 | 24 | 0 | 136.0 | 499.5 | 0.041 s | [result](users_c004.json) · [log](users_c004.log) · [prompts](prompts/users_c004.jsonl) · [per request](requests/users_c004.csv) · [answers](answers/users_c004.jsonl) |
| users_c008 | users | 1004 | 24 | 0 | 96.7 | 660.9 | 0.057 s | [result](users_c008.json) · [log](users_c008.log) · [prompts](prompts/users_c008.jsonl) · [per request](requests/users_c008.csv) · [answers](answers/users_c008.jsonl) |
| users_c016 | users | 1005 | 48 | 0 | 66.6 | 888.3 | 0.072 s | [result](users_c016.json) · [log](users_c016.log) · [prompts](prompts/users_c016.jsonl) · [per request](requests/users_c016.csv) · [answers](answers/users_c016.jsonl) |
| users_c032 | users | 1006 | 96 | 0 | 45.8 | 1155.6 | 0.077 s | [result](users_c032.json) · [log](users_c032.log) · [prompts](prompts/users_c032.jsonl) · [per request](requests/users_c032.csv) · [answers](answers/users_c032.jsonl) |
| users_c064 | users | 1007 | 192 | 0 | 36.1 | 1685.4 | 0.091 s | [result](users_c064.json) · [log](users_c064.log) · [prompts](prompts/users_c064.jsonl) · [per request](requests/users_c064.csv) · [answers](answers/users_c064.jsonl) |
| users_c1024 | users | 1011 | 3072 | 0 | 8.9 | 6041.7 | 5.23 s | [result](users_c1024.json) · [log](users_c1024.log) · [prompts](prompts/users_c1024.jsonl) · [per request](requests/users_c1024.csv) · [answers](answers/users_c1024.jsonl) |
| users_c128 | users | 1008 | 384 | 0 | 28.0 | 2473.4 | 0.116 s | [result](users_c128.json) · [log](users_c128.log) · [prompts](prompts/users_c128.jsonl) · [per request](requests/users_c128.csv) · [answers](answers/users_c128.jsonl) |
| users_c2048 | users | 1012 | 6144 | 0 | 8.6 | 6335.8 | 30.982 s | [result](users_c2048.json) · [log](users_c2048.log) · [prompts](prompts/users_c2048.jsonl) · [per request](requests/users_c2048.csv) · [answers](answers/users_c2048.jsonl) |
| users_c256 | users | 1009 | 768 | 0 | 20.2 | 3685.9 | 0.164 s | [result](users_c256.json) · [log](users_c256.log) · [prompts](prompts/users_c256.jsonl) · [per request](requests/users_c256.csv) · [answers](answers/users_c256.jsonl) |
| users_c512 | users | 1010 | 1536 | 0 | 12.9 | 5121.9 | 0.255 s | [result](users_c512.json) · [log](users_c512.log) · [prompts](prompts/users_c512.jsonl) · [per request](requests/users_c512.csv) · [answers](answers/users_c512.jsonl) |
| context_0001024 | context | 1013 | 3 | 0 | 238.7 | 228.9 | 0.05 s | [result](context_0001024.json) · [log](context_0001024.log) · [prompts](prompts/context_0001024.jsonl) · [per request](requests/context_0001024.csv) · [answers](answers/context_0001024.jsonl) |
| context_0008192 | context | 1014 | 3 | 0 | 236.4 | 205.7 | 0.165 s | [result](context_0008192.json) · [log](context_0008192.log) · [prompts](prompts/context_0008192.jsonl) · [per request](requests/context_0008192.csv) · [answers](answers/context_0008192.jsonl) |
| context_0032768 | context | 1015 | 3 | 0 | 233.2 | 136.5 | 0.779 s | [result](context_0032768.json) · [log](context_0032768.log) · [prompts](prompts/context_0032768.jsonl) · [per request](requests/context_0032768.csv) · [answers](answers/context_0032768.jsonl) |
| context_0131072 | context | 1016 | 3 | 0 | 222.1 | 40.8 | 5.125 s | [result](context_0131072.json) · [log](context_0131072.log) · [prompts](prompts/context_0131072.jsonl) · [per request](requests/context_0131072.csv) · [answers](answers/context_0131072.jsonl) |
| context_0261888 | context | 1017 | 3 | 0 | 205.8 | 15.1 | 15.765 s | [result](context_0261888.json) · [log](context_0261888.log) · [prompts](prompts/context_0261888.jsonl) · [per request](requests/context_0261888.csv) · [answers](answers/context_0261888.jsonl) |
| longdocs_c001 | longdocs | 1018 | 4 | 0 | 235.7 | 173.6 | 0.779 s | [result](longdocs_c001.json) · [log](longdocs_c001.log) · [prompts](prompts/longdocs_c001.jsonl) · [per request](requests/longdocs_c001.csv) · [answers](answers/longdocs_c001.jsonl) |
| longdocs_c004 | longdocs | 1019 | 8 | 0 | 109.6 | 314.1 | 1.834 s | [result](longdocs_c004.json) · [log](longdocs_c004.log) · [prompts](prompts/longdocs_c004.jsonl) · [per request](requests/longdocs_c004.csv) · [answers](answers/longdocs_c004.jsonl) |
| longdocs_c016 | longdocs | 1020 | 32 | 0 | 30.5 | 431.6 | 1.795 s | [result](longdocs_c016.json) · [log](longdocs_c016.log) · [prompts](prompts/longdocs_c016.jsonl) · [per request](requests/longdocs_c016.csv) · [answers](answers/longdocs_c016.jsonl) |
| longdocs_c032 | longdocs | 1021 | 64 | 0 | 15.8 | 455.0 | 1.674 s | [result](longdocs_c032.json) · [log](longdocs_c032.log) · [prompts](prompts/longdocs_c032.jsonl) · [per request](requests/longdocs_c032.csv) · [answers](answers/longdocs_c032.jsonl) |
| longdocs_c064 | longdocs | 1022 | 128 | 0 | 7.2 | 414.0 | 2.266 s | [result](longdocs_c064.json) · [log](longdocs_c064.log) · [prompts](prompts/longdocs_c064.jsonl) · [per request](requests/longdocs_c064.csv) · [answers](answers/longdocs_c064.jsonl) |
| longdocs_c128 | longdocs | 1023 | 256 | 0 | 3.4 | 334.3 | 43.935 s | [result](longdocs_c128.json) · [log](longdocs_c128.log) · [prompts](prompts/longdocs_c128.jsonl) · [per request](requests/longdocs_c128.csv) · [answers](answers/longdocs_c128.jsonl) |
| longdocs_c256 | longdocs | 1024 | 512 | 0 | 2.9 | 316.7 | 261.771 s | [result](longdocs_c256.json) · [log](longdocs_c256.log) · [prompts](prompts/longdocs_c256.jsonl) · [per request](requests/longdocs_c256.csv) · [answers](answers/longdocs_c256.jsonl) |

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
