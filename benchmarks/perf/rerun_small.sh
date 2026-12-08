#!/usr/bin/env bash
# Driver (2026-12-08): full re-runs of phonellm-mini-alpha-2 and qwen3.5-4b after small_models_runs.sh.
# Their first runs lost the 1024- and 2048-user steps to the benchmark client's open-file limit
# (fixed in run_perf.sh with --ulimit nofile). Same settings otherwise.
# For each model: start its compose service (requests processed at once capped by MAX_SEQS: 2048,
#    falling back to 1024 then 512 if the server will not start), smoke-test one chat reply, run
#    run_perf.sh with users up to 2048 and long documents up to 256, save the server's KV-cache lines,
#    analyze, stop. A model that never starts is logged and skipped.
# Ends by starting Qwen4-35B-A3B.
set -u
P=/data/benchmarks/perf
log() { echo "[$(date -u +%T)] $*"; }
NOTHINK='{"chat_template_kwargs":{"enable_thinking":false}}'
USERS="1 2 4 8 16 32 64 128 256 512 1024 2048"
LONG="1 4 16 32 64 128 256"
# id | model dir | extra body | prompt lengths for the context test
MODELS=(
  "phonellm-mini-alpha-2|phonellm-mini-alpha-2-fp8|$NOTHINK|1024 8192 32768 131072 261888"
  "qwen3.5-4b|Qwen3.5-4B|$NOTHINK|1024 8192 32768 131072 261888"
)
wait_healthy() {  # wait_healthy <container>: up to 30 min; fail fast if the container exits
  for i in $(seq 360); do
    curl -sf localhost:8000/health >/dev/null && return 0
    [ "$(docker inspect -f '{{.State.Running}}' "$1" 2>/dev/null)" = true ] || return 1
    sleep 5
  done; return 1; }
stop_all() { for d in /data/services/*/; do docker compose -f $d/compose.yaml down >/dev/null 2>&1; done; }

log "waiting for small_models_runs.sh to finish"
while pgrep -f "bash ./small_models_runs.sh" >/dev/null; do sleep 20; done

for entry in "${MODELS[@]}"; do
  IFS='|' read -r id dir body ctx <<<"$entry"
  started=
  for seqs in 2048 1024 512; do
    log "=== $id: starting (max-num-seqs $seqs)"
    stop_all
    MAX_SEQS=$seqs docker compose -f /data/services/$id/compose.yaml up -d
    if wait_healthy "$id"; then started=$seqs; break; fi
    log "!!! $id did not start with max-num-seqs $seqs; last log lines:"; docker logs --tail 25 "$id" 2>&1 | sed 's/^/    /'
    docker logs "$id" > $P/startup-fail-$id-$seqs.log 2>&1
  done
  [ -z "$started" ] && { log "!!! skipping $id"; stop_all; continue; }
  reply=$(curl -s localhost:8000/v1/chat/completions -H 'content-type: application/json' -d "$(python3 -c "
import json,sys; b=json.loads(sys.argv[2]); b.update(model=sys.argv[1],max_tokens=60,messages=[{'role':'user','content':'Say hello to a caller in one short sentence.'}]); print(json.dumps(b))" "$id" "$body")")
  log "smoke reply: $(python3 -c "import json,sys; d=json.loads(sys.argv[1]); m=d['choices'][0]['message']; print(repr((m.get('content') or '')[:150]), 'reasoning:', bool(m.get('reasoning_content') or m.get('reasoning')), d['usage'])" "$reply" 2>&1 | head -2)"
  log "$id benchmark"
  MODEL=$id TOKENIZER=/data/models/$dir IMAGE=vllm/vllm-openai:latest EXTRA_BODY="$body" CTX_LENS_OVERRIDE="$ctx" \
    USERS_OVERRIDE="$USERS" LONG_OVERRIDE="$LONG" $P/run_perf.sh
  R=$(ls -d $P/results/$id/2026* 2>/dev/null | sort | tail -1)
  docker logs "$id" 2>&1 | sed 's/\x1b\[[0-9;]*m//g' | grep -E "KV cache|Maximum concurrency|max_num_batched_tokens|max_num_seqs|num_gpu_blocks|block_size|Model loading took|CUDA graph|non-default args" > "$R/server-kv-cache.log"
  MAX_SEQS=$started docker compose -f /data/services/$id/compose.yaml config > "$R/compose.resolved.yaml"
  python3 $P/analyze.py "$R" | tail -2
  log "=== $id done -> $R"
done

log "start Qwen4-35B-A3B"
stop_all
docker compose -f /data/services/qwen4-35b-a3b/compose.yaml up -d
wait_healthy qwen4-35b-a3b && log "qwen4-35b-a3b serving"
log "ALL DONE"
