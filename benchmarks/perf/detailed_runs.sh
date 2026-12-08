#!/usr/bin/env bash
# One-off driver (2026-12-08): detailed repeat runs of both models, then prompts for the original runs.
set -u
P=/data/benchmarks/perf
log() { echo "[$(date -u +%T)] $*"; }
wait_healthy() { for i in $(seq 180); do curl -sf localhost:8000/health >/dev/null && return 0; sleep 5; done; return 1; }
kvlog() { docker logs "$1" 2>&1 | sed 's/\x1b\[[0-9;]*m//g' | grep -E "$2" > "$3/server-kv-cache.log"; }
last() { ls -d $P/results/$1/2026120[89]-* 2>/dev/null | sort | tail -1; }

log "gpt-oss detailed run"
wait_healthy || { log "gpt-oss server not healthy"; exit 1; }
MODEL=gpt-oss-120b TOKENIZER=/data/models/gpt-oss-120b IMAGE=vllm/vllm-openai:latest EXTRA_BODY='{"reasoning_effort":"low"}' \
  CTX_LENS_OVERRIDE="1024 8192 32768 130816" $P/run_perf.sh
G=$(last gpt-oss-120b); kvlog gpt-oss-120b "scheduler.py:354|gpu_worker.py:795|kv_cache_utils.py:862|extensible_kv_cache.py:693|kv_cache_utils.py:1168" "$G"
python3 $P/analyze.py "$G" | tail -2

log "switch to qwen4"
docker compose -f /data/services/gpt-oss-120b/compose.yaml down
docker compose -f /data/services/qwen4-35b-a3b/compose.yaml up -d
wait_healthy || { log "qwen server not healthy"; exit 1; }
log "qwen4 detailed run"
$P/run_perf.sh
Q=$(last qwen4-35b-a3b); kvlog qwen4-35b-a3b "interface.py:1195|interface.py:1222|gpu_worker.py:862|kv_cache_utils.py:909|extensible_kv_cache.py:(700|536)|kv_cache_utils.py:1218|kv_cache_planning.py:1223" "$Q"
python3 $P/analyze.py "$Q" | tail -2

log "prompts for the original runs"
TOKENIZER=/data/models/Qwen4-35B-A3B IMAGE=vllm/vllm-openai:qwen4 EXTRA_BODY='{"reasoning_effort":"none"}' \
  $P/prompts_for_run.sh $P/results/qwen4-35b-a3b/20261207-212702
python3 $P/analyze.py $P/results/qwen4-35b-a3b/20261207-212702 | tail -1
TOKENIZER=/data/models/gpt-oss-120b IMAGE=vllm/vllm-openai:latest EXTRA_BODY='{"reasoning_effort":"low"}' \
  $P/prompts_for_run.sh $P/results/gpt-oss-120b/20261207-230642
python3 $P/analyze.py $P/results/gpt-oss-120b/20261207-230642 | tail -1

log "switch back to gpt-oss"
docker compose -f /data/services/qwen4-35b-a3b/compose.yaml down
docker compose -f /data/services/gpt-oss-120b/compose.yaml up -d
wait_healthy && log "gpt-oss serving again"
log "ALL DONE gpt=$G qwen=$Q"
