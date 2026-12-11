# Self-hosted LLM serving on one RTX PRO 6000 (96 GB)

Setup, serving configs, usage monitoring and a speed/capacity benchmark for running open-weight
LLMs with [vLLM](https://github.com/vllm-project/vllm) on a single NVIDIA RTX PRO 6000 Blackwell
(96 GB) cloud VM.

![Benchmark charts: Qwen4-35B-A3B and gpt-oss-120b speed, latency and capacity](docs/benchmark-qwen4-35b-a3b.png)

Live dashboard: [llm-benchmark-dashboard](https://llm-benchmark-dashboard-roan.vercel.app/) ([source](https://github.com/quirq-ai/llm-benchmark-dashboard)).

## Key findings (Qwen4-35B-A3B, BF16, thinking off)

| | |
|---|---|
| Speed for one user | **~195 tokens/s** (real chats; speculative decoding keeps ~2.5 tokens per step) |
| Time to first token, one user | **~40 ms** for a short prompt, **1.3 s** at 32K tokens, **54 s** at 1M tokens |
| Prompt reading (prefill) | **~17–27K tokens/s** at every length up to 1M |
| Requests processed at once | **39** for short chats, **24** with 32K-token prompts; the rest queue |
| Total output, fully loaded | **~1,500 tokens/s** (short chats), **~330 tokens/s** (32K-token prompts) |
| Failed requests | **0** across 3,630 requests, up to 512 simultaneous users |

**The concurrency cap is a cache-layout limit, not a GPU limit.** Qwen4 mixes linear attention
(Gated DeltaNet) with sparse attention, so vLLM sets the KV-cache block size to 2,176 tokens to make
both kinds of state share one page size; the cache holds 1,019 such blocks (about 2.06M tokens). At the
cap, 39 short chats (about 19K tokens of text in total) fill 99.6% of the cache, so each request reserves
about 26 blocks however short it is: the cache fills with reserved blocks long before it fills
with text. Past the cap, extra users wait in line: median time to first token goes from 0.2 s at 32 users to
58 s at 512. Tuning this (e.g. prefix-caching or block-size settings) is an open next step.

## Key findings (gpt-oss-120b, MXFP4, reasoning effort low)

Same benchmark, same steps and seeds. gpt-oss-120b supports at most 131,072 tokens, so the prompt-length
test stops at 130,816 tokens in + 256 out (`CTX_LENS_OVERRIDE="1024 8192 32768 130816"`).

| | |
|---|---|
| Speed for one user | **~184 tokens/s** (no speculative decoding) |
| Time to first token, one user | **~42 ms** for a short prompt, **1.7 s** at 32K tokens, **12.7 s** at 131K tokens |
| Prompt reading (prefill) | **~10–24K tokens/s**, falling at the longest prompts |
| Requests processed at once | **no cap reached** with short chats (511 running at 512 users, cache 72% full); **11** with 32K-token prompts |
| Total output | **4,483 tokens/s** at 512 users and still rising (short chats); **~190 tokens/s** with 32K-token prompts |
| Failed requests | **0** across 3,624 requests |

gpt-oss uses 64-token cache blocks, so short chats hold little cache each and all 512 users run at once,
each more slowly (14 tokens/s at 512). Its cache is small, though (about 343K tokens at
`--gpu-memory-utilization 0.90`), so only 11 long documents of 32K tokens fit at once. Results:
[`benchmarks/perf/results/gpt-oss-120b/`](benchmarks/perf/results/gpt-oss-120b/).

Full numbers: [`benchmarks/perf/results/`](benchmarks/perf/results/) (raw `vllm bench serve` JSON
and logs, tidy CSVs in `summary/`, and the vLLM startup lines on the KV-cache layout in
`server-kv-cache.log`).

## Hardware

| Component | |
|---|---|
| GPU | 1× NVIDIA RTX PRO 6000 Blackwell Server Edition, 96 GB, 600 W, sm_120 |
| CPU | AMD EPYC 9B45, 24 cores / 48 threads |
| RAM | 176 GiB |
| Disks | 200 GB NVMe boot disk, 1 TB NVMe data disk mounted at `/data` |
| OS | Debian 12, NVIDIA driver 620.70, CUDA 13.5 toolkit |

## Repository layout

```
services/
  gpt-oss-120b/compose.yaml     vLLM serving openai/gpt-oss-120b (MXFP4, 131K context)
  qwen4-35b-a3b/compose.yaml    vLLM serving Qwen/Qwen4-35B-A3B (BF16, 1M context)
monitoring/
  llm-stats                     prints request counts, tokens and latency percentiles from vLLM /metrics
  llm-stats-snapshot            hourly snapshot of the same, appended to /data/metrics/
  systemd/                      the hourly timer for llm-stats-snapshot
benchmarks/perf/
  README.md                     the benchmark guide: tests, questions, runner, files, columns
  run_perf.sh                   speed / latency / capacity benchmark (vllm bench serve)
  dump_prompts.py               writes the exact prompts a step sends (vLLM's own sampling code)
  prompts_for_run.sh            rebuilds prompts/ and steps.tsv for runs made before they were saved
  analyze.py                    turns a results folder into summary CSVs, per-request files and a README
  dashboard/index.html          the chart page (for a Claude "Data" dashboard)
  preview/render.py             renders that page locally to PNG with Playwright
  results/<model>/<run>/        raw and summarized results, one folder per run, each with a README
benchmarks/swe/
  README.md                     agentic coding benchmark guide: SWE-bench Verified Mini, harness, grading, files
  run_swe.sh                    runs mini-SWE-agent on the 50 tasks against the server, then the official grader
  summarize.py                  results.csv, summary.json, readable trajectories and a README per run
  tasks.csv, mini_ids.txt       the 50 tasks: repo, difficulty, issue title, test counts
  results/<model>/<run>/        every agent conversation, patch, test log and grade
docs/                           images used in this README
```

Paths in the scripts assume models in `/data/models/`, these files in `/data/`, and the API on
`127.0.0.1:8000`; adjust them for your machine.

## 1. Machine setup

```bash
# Docker Engine + Compose (official repo)
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/debian bookworm stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list
sudo apt-get update && sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# NVIDIA Container Toolkit, so containers can use the GPU
curl -fsSL https://nvidia.github.io/libnvidia-container/gpgkey | sudo gpg --dearmor -o /usr/share/keyrings/nvidia-container-toolkit-keyring.gpg
curl -fsSL https://nvidia.github.io/libnvidia-container/stable/deb/nvidia-container-toolkit.list \
  | sed 's#deb https://#deb [signed-by=/usr/share/keyrings/nvidia-container-toolkit-keyring.gpg] https://#g' \
  | sudo tee /etc/apt/sources.list.d/nvidia-container-toolkit.list
sudo apt-get update && sudo apt-get install -y nvidia-container-toolkit
sudo nvidia-ctk runtime configure --runtime=docker && sudo systemctl restart docker
docker run --rm --gpus all ubuntu nvidia-smi -L     # should list the GPU

# CUDA toolkit (only needed to compile CUDA code, e.g. flash-attention; the driver is already installed)
curl -fsSLO https://developer.download.nvidia.com/compute/cuda/repos/debian12/x86_64/cuda-keyring_1.1-1_all.deb
sudo dpkg -i cuda-keyring_1.1-1_all.deb && sudo apt-get update && sudo apt-get install -y cuda-toolkit-13-5
echo 'export PATH=/usr/local/cuda/bin:$PATH' | sudo tee /etc/profile.d/cuda.sh
```

## 2. Download models

```bash
python3 -m venv /data/tools/hf-venv && /data/tools/hf-venv/bin/pip install huggingface_hub
/data/tools/hf-venv/bin/hf download openai/gpt-oss-120b --local-dir /data/models/gpt-oss-120b \
  --exclude "original/*" --exclude "metal/*"                                   # ~61 GB
/data/tools/hf-venv/bin/hf download Qwen/Qwen4-35B-A3B --local-dir /data/models/Qwen4-35B-A3B   # ~106 GB
```

## 3. Serve

Only one model fits on the GPU at a time, and every model uses port 8000. Qwen4-35B-A3B is the
default: its compose file has `restart: unless-stopped`, so it starts again after a reboot; every
other model is `restart: "no"` and has to be started by hand (stop the running one first).

```bash
docker compose -f services/qwen4-35b-a3b/compose.yaml up -d      # ~5 min to load
docker compose -f services/qwen4-35b-a3b/compose.yaml down
docker compose -f services/gpt-oss-120b/compose.yaml up -d       # ~2 min to load
```

| | gpt-oss-120b | Qwen4-35B-A3B |
|---|---|---|
| Weights | ~61 GB, MXFP4 as released | ~106 GB BF16: 72.7 GB on GPU + 41 GB n-gram table in RAM |
| Context | 131,072 | 1,048,576 |
| vLLM image | `vllm/vllm-openai:latest` | `vllm/vllm-openai:qwen4` (early support build) |
| Notes | | needs `--trust-remote-code`; NVFP4 KV cache; MTP speculative decoding; `reasoning_effort` none/low/high/xhigh |

The API is OpenAI-compatible and bound to localhost. Reach it from another machine with an SSH tunnel:

```bash
ssh -N -L 8000:127.0.0.1:8000 <user>@<server>
curl http://localhost:8000/v1/chat/completions -H "Content-Type: application/json" \
  -d '{"model":"qwen4-35b-a3b","messages":[{"role":"user","content":"Hello"}],"reasoning_effort":"none"}'
```

## 4. Usage monitoring

```bash
monitoring/llm-stats          # totals and p50/p90/p99 latency since the server started
```

`llm-stats-snapshot` runs hourly (systemd timer in `monitoring/systemd/`) and appends what happened in
that hour (requests, tokens, speed, latency percentiles) to `/data/metrics/llm-stats.jsonl` and a
readable `llm-stats.log`. It handles server restarts and model switches. vLLM's histograms have a
smallest bucket of 0.3 s for queue / prefill / end-to-end time, so values below that are stored as
`"<0.3"` rather than a made-up exact number.

## 5. Benchmark

**Full guide: [benchmarks/perf/README.md](benchmarks/perf/README.md)**: what each test asks (with
the real questions), how the runner works step by step, the exact command of every step, how to
run it, and what every file and column in a results folder means. Every prompt sent is in each
run's `prompts/` folder, and every request's numbers are in `requests/`; detailed runs also keep
each answer in `answers/`.

```bash
# ShareGPT conversations, used for the realistic multi-user test
/data/tools/hf-venv/bin/hf download anon8231489123/ShareGPT_Vicuna_unfiltered \
  ShareGPT_V3_unfiltered_cleaned_split.json --repo-type dataset --local-dir /data/benchmarks/datasets

benchmarks/perf/run_perf.sh quick      # ~3 min smoke test
benchmarks/perf/run_perf.sh            # full run, ~30 min
python3 benchmarks/perf/analyze.py benchmarks/perf/results/<model>/<timestamp>
```

For another model: `MODEL=gpt-oss-120b TOKENIZER=/data/models/gpt-oss-120b IMAGE=vllm/vllm-openai:latest CTX_LENS_OVERRIDE="1024 8192 32768 130816"
EXTRA_BODY='{"reasoning_effort":"low"}' benchmarks/perf/run_perf.sh`.

Three tests, with server state (running / waiting requests, KV-cache use, GPU load) sampled every second:

1. **Users**: real ShareGPT conversations at 1 → 512 simultaneous users.
2. **Context**: one user, exact-length prompts of 1K → 1M tokens.
3. **Long documents**: 32K-token prompts at 1 → 128 simultaneous users.

Every step uses a fresh random seed, so no step is served from the prefix cache of an earlier one
(worst case: every user sends a brand-new prompt). Synthetic random-token prompts make the speculative
decoder's acceptance rate jumpy, so the per-user writing speed in the context test varies between
~120 and ~300 tokens/s without a real trend.

## 6. Agentic coding benchmark: SWE-bench Verified Mini

**Full guide: [benchmarks/swe/README.md](benchmarks/swe/README.md).** The model works alone in a
terminal on 50 real GitHub issues from Django and Sphinx, through
[mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent), with no network in the task
container. The official SWE-bench grader then runs each project's own tests on the patch.

```bash
cd benchmarks/swe && python3 -m venv .venv && .venv/bin/pip install "mini-swe-agent==2.4.6" "swebench==5.0.2"
MODEL=qwen4-35b-a3b ./run_swe.sh       # ~45 min agent + ~2 min grading with 8 tasks at once
```

| Model (text mode) | Resolved | Agent time |
|---|---|---|
| Qwen4-35B-A3B (thinking on) | **35 of 50 (70%)** | 43 min |
| Gemma-4-31B | 27 of 50 | 69 min |
| Inkling-2-Mini (thinking on) | 21 of 50 | 127 min |
| Devstral-Small-2-24B | 21 of 50 | 182 min |
| Qwen3.5-9B | 17 of 50 | 35 min |
| Qwen3.5-4B | 17 of 50 | 30 min |
| Gemma-4-26B-A4B | 17 of 50 | 63 min |
| GLM-4.7-Flash (thinking on) | 15 of 50 | 228 min |
| Qwen3.6-35B-A3B-FP8 | 14 of 50 | 12 min |
| gpt-oss-120b (reasoning medium) | 12 of 50 | 39 min |
| Nemotron-3.5-Lightning-30B-A3B (thinking on) | 9 of 50 | 70 min |
| Gemma-4-12B | 6 of 50 | 115 min |
| Nemotron-3.5-Bolt-E4B | 5 of 50 | 8 min |
| phonellm-mini-alpha-2 | 3 of 50 | 32 min |
| Gemma-4-E4B | 2 of 50 | 8 min |
| gpt-oss-20b (reasoning medium) | 1 of 50 | 1 min |

Most of the gap below Qwen4 is the text-mode reply format, not coding: see the
[runs table](benchmarks/swe/README.md#runs-so-far) for what each model's failures were, and why
gpt-oss fails in both text and tool-calling mode.
