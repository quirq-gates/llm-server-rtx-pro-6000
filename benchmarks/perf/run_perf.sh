#!/usr/bin/env bash
# Speed / latency / capacity benchmark for the vLLM server on 127.0.0.1:8000.
#
#   Test 1 "users"    : real ChatGPT conversations (ShareGPT), 1 -> 512 simultaneous users.
#                       How speed per user and total throughput change as more people use it.
#   Test 2 "context"  : one user, prompt length 1K -> 1M tokens (exact-length synthetic prompts).
#                       How long it takes to start answering, and how fast it writes, with huge inputs.
#   Test 3 "longdocs" : 32K-token prompts (a long document each), 1 -> 128 simultaneous users.
#                       How many users with long documents fit before requests start to queue.
#   Every step uses a new random seed, so no step benefits from the prefix cache of a previous one
#   (worst case: every user sends a brand-new prompt).
#   Sampler           : every second records running / waiting requests, KV-cache use, GPU load.
#
# Usage:  run_perf.sh [quick]
#   env: MODEL (served name), TOKENIZER (host path), IMAGE (vLLM image), EXTRA_BODY (JSON),
#        CTX_LENS_OVERRIDE (space-separated prompt lengths for test 2, for models with a shorter context)
set -euo pipefail

MODEL=${MODEL:-qwen4-35b-a3b}
TOKENIZER=${TOKENIZER:-/data/models/Qwen4-35B-A3B}
IMAGE=${IMAGE:-vllm/vllm-openai:qwen4}
EXTRA_BODY=${EXTRA_BODY:-'{"reasoning_effort":"none"}'}
BASE=http://127.0.0.1:8000
OUT=/data/benchmarks/perf/results/${MODEL}/$(date -u +%Y%m%d-%H%M%S)
mkdir -p "$OUT"
QUICK=${1:-}

if [ "$QUICK" = quick ]; then
  USERS_C=(1 4 16); CTX_LENS=(1024 32768); LONG_C=(1 4)
else
  USERS_C=(1 2 4 8 16 32 64 128 256 512)
  CTX_LENS=(1024 8192 32768 131072 262144 524288 1000000)
  [ -n "${CTX_LENS_OVERRIDE:-}" ] && read -ra CTX_LENS <<<"$CTX_LENS_OVERRIDE"
  LONG_C=(1 4 16 32 64 128)
fi

curl -sf $BASE/health >/dev/null || { echo "server not healthy at $BASE"; exit 1; }
echo "results -> $OUT"
printf '{"model":"%s","started":"%s","gpu":"%s","extra_body":%s}\n' "$MODEL" "$(date -u +%FT%TZ)" \
  "$(nvidia-smi --query-gpu=name --format=csv,noheader)" "$EXTRA_BODY" > "$OUT/meta.json"
curl -s $BASE/v1/models > "$OUT/models.json"

# ---- sampler: one CSV row per second for the whole run ----
echo "idle" > "$OUT/.phase"
(
  echo "time,phase,running,waiting,kv_cache_usage,gpu_util,gpu_mem_mib,gpu_power_w"
  while [ -f "$OUT/.phase" ]; do
    m=$(curl -s -m 2 $BASE/metrics || true)
    r=$(awk '/^vllm:num_requests_running\{/{s+=$2} END{print s+0}' <<<"$m")
    w=$(awk '/^vllm:num_requests_waiting\{/{s+=$2} END{print s+0}' <<<"$m")
    k=$(awk '/^vllm:kv_cache_usage_perc\{/{s+=$2} END{print s+0}' <<<"$m")
    g=$(nvidia-smi --query-gpu=utilization.gpu,memory.used,power.draw --format=csv,noheader,nounits | tr -d ' ')
    echo "$(date -u +%s.%N | cut -c1-14),$(cat "$OUT/.phase" 2>/dev/null || echo end),$r,$w,$k,$g"
    sleep 1
  done
) > "$OUT/samples.csv" &
SAMPLER=$!
trap 'rm -f "$OUT/.phase"; wait $SAMPLER 2>/dev/null || true' EXIT

SEED=1000
bench() {  # bench <phase-label> <result-file> <args...>
  local label=$1 file=$2; shift 2
  SEED=$((SEED + 1))   # fresh prompts every step, so the prefix cache cannot reuse earlier work
  echo "$label" > "$OUT/.phase"
  echo "[$(date -u +%T)] $label"
  docker run --rm --network host --entrypoint vllm --user "$(id -u):$(id -g)" -e HOME=/tmp \
    -v /data/benchmarks:/bench -v "$TOKENIZER":/tokenizer:ro "$IMAGE" bench serve \
    --base-url $BASE --model "$MODEL" --tokenizer /tokenizer --trust-remote-code \
    --percentile-metrics ttft,tpot,itl,e2el --metric-percentiles 50,90,99 \
    --save-result --result-dir "${OUT/\/data\/benchmarks/\/bench}" --result-filename "$file" \
    --disable-tqdm --seed $SEED "$@" > "$OUT/${file%.json}.log" 2>&1 \
    || echo "   !! failed, see ${file%.json}.log"
  grep -E "Successful requests|Failed requests|Output token throughput|Median TTFT|Median TPOT" "$OUT/${file%.json}.log" | sed 's/^/   /' || true
  echo "idle" > "$OUT/.phase"; sleep 5   # let the server drain between steps
}

# ---- Test 1: simultaneous users, real conversations ----
for c in "${USERS_C[@]}"; do
  n=$(( c * 3 > 24 ? c * 3 : 24 ))
  bench "users c=$c" "users_c$(printf %03d $c).json" \
    --backend openai-chat --endpoint /v1/chat/completions --extra-body "$EXTRA_BODY" \
    --dataset-name sharegpt --dataset-path /bench/datasets/ShareGPT_V3_unfiltered_cleaned_split.json \
    --num-prompts $n --max-concurrency $c
done

# ---- Test 2: prompt length, one user ----
for L in "${CTX_LENS[@]}"; do
  n=$(( L >= 262144 ? 2 : 3 ))
  bench "context len=$L" "context_$(printf %07d $L).json" \
    --backend openai --endpoint /v1/completions \
    --dataset-name random --random-input-len $L --random-output-len 256 --random-range-ratio 0 \
    --ignore-eos --num-prompts $n --max-concurrency 1 --num-warmups 0
done

# ---- Test 3: long-document users (32K prompt each) ----
for c in "${LONG_C[@]}"; do
  n=$(( c * 2 > 4 ? c * 2 : 4 ))
  bench "longdocs c=$c" "longdocs_c$(printf %03d $c).json" \
    --backend openai --endpoint /v1/completions \
    --dataset-name random --random-input-len 32768 --random-output-len 512 --random-range-ratio 0 \
    --ignore-eos --num-prompts $n --max-concurrency $c
done

echo "[$(date -u +%T)] done -> $OUT"
