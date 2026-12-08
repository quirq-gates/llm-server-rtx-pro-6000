#!/usr/bin/env bash
# Driver (2026-12-08): MMLU-Pro (2,000-question sample) on every model, one at a time, fastest first.
# Thinking off as each model is served for chat (gpt-oss: reasoning effort low). Ends with Qwen4 serving.
set -u
Q=/data/benchmarks/quality
PY=/data/tools/eval-venv/bin/python
log() { echo "[$(date -u +%T)] $*"; }
NOTHINK='{"chat_template_kwargs":{"enable_thinking":false}}'
MODELS=(
  "gpt-oss-20b|{\"reasoning_effort\":\"low\"}"
  "qwen3.5-4b|$NOTHINK"
  "phonellm-mini-alpha-2|$NOTHINK"
  "qwen3.5-9b|$NOTHINK"
  "qwen3.6-35b-a3b-fp8|$NOTHINK"
  "gemma-4-26b-a4b|$NOTHINK"
  "gpt-oss-120b|{\"reasoning_effort\":\"low\"}"
  "qwen4-35b-a3b|{\"reasoning_effort\":\"none\"}"
)
wait_healthy() { for i in $(seq 360); do curl -sf localhost:8000/health >/dev/null && return 0
  [ "$(docker inspect -f '{{.State.Running}}' "$1" 2>/dev/null)" = true ] || return 1; sleep 5; done; return 1; }
stop_all() { for d in /data/services/*/; do docker compose -f $d/compose.yaml down >/dev/null 2>&1; done; }

for entry in "${MODELS[@]}"; do
  IFS='|' read -r id body <<<"$entry"
  log "=== $id: starting"
  if [ "$(docker ps --format '{{.Names}}')" != "$id" ]; then
    stop_all; docker compose -f /data/services/$id/compose.yaml up -d
  fi
  if ! wait_healthy "$id"; then log "!!! $id did not start"; docker logs --tail 30 "$id" 2>&1 | sed 's/^/    /'; continue; fi
  OUT=$Q/results/$id/mmlu-pro__$(date -u +%Y%m%d-%H%M%S)
  log "$id MMLU-Pro -> $OUT"
  $PY $Q/run_mmlu_pro.py "$id" "$OUT" --extra-body "$body" --concurrency 256 --max-tokens 8192
  cp /data/services/$id/compose.yaml "$OUT/compose.yaml"
  log "=== $id done"
done
docker ps --format '{{.Names}}' | grep -q qwen4-35b-a3b || { stop_all; docker compose -f /data/services/qwen4-35b-a3b/compose.yaml up -d; wait_healthy qwen4-35b-a3b; }
log "ALL DONE (qwen4-35b-a3b serving)"
