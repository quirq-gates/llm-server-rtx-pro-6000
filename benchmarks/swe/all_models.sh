#!/usr/bin/env bash
# Runs SWE-bench Verified Mini on each model in turn: swap the vLLM server, run run_swe.sh,
# copy the run into the llm-server repo and push it. Puts Qwen4 back on the GPU at the end.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
SERVICES=/data/services
REPO=/data/llm-server
log() { echo "[$(date -u +%T)] $*"; }

# model|service dir|extra request body
MODELS=(
  'gpt-oss-120b|gpt-oss-120b|{"reasoning_effort":"medium"}'
  'gpt-oss-20b|gpt-oss-20b|{"reasoning_effort":"medium"}'
  'qwen3.6-35b-a3b-fp8|qwen3.6-35b-a3b-fp8|{}'
  'gemma-4-26b-a4b|gemma-4-26b-a4b|{}'
  'qwen3.5-9b|qwen3.5-9b|{}'
)

serve() {  # stop whatever holds port 8000, start $1, wait until it lists model $2
  for c in $(docker ps --filter publish=8000 --format '{{.Names}}'); do
    d=$(docker inspect "$c" --format '{{index .Config.Labels "com.docker.compose.project.working_dir"}}')
    log "stopping $c"; docker compose -f "$d/compose.yaml" down >/dev/null 2>&1 || docker stop "$c" >/dev/null
  done
  log "starting $1"; docker compose -f "$SERVICES/$1/compose.yaml" up -d >/dev/null 2>&1
  for i in $(seq 240); do
    curl -sf localhost:8000/v1/models 2>/dev/null | grep -q "\"$2\"" && { log "$2 is serving"; return 0; }
    sleep 5
  done
  log "$2 did not come up in 20 min"; return 1
}

publish() {  # copy the run folder into the repo and push it
  run_dir=$1; model=$2
  rel=${run_dir#$HERE/}
  mkdir -p "$REPO/benchmarks/swe/$(dirname "$rel")"
  rsync -a "$run_dir/" "$REPO/benchmarks/swe/$rel/"
  cp "$HERE/run_swe.sh" "$HERE/summarize.py" "$REPO/benchmarks/swe/"
  if grep -rqF "$HOME" "$REPO/benchmarks/swe/$rel"; then log "home path found in $rel, not pushing"; return 1; fi
  res=$(python3 -I -c "import json;s=json.load(open('$run_dir/summary.json'));print(f\"{s['resolved']} of {s['tasks']}\")")
  (cd "$REPO" && git add -A benchmarks/swe && \
   git -c user.name=quirq-gates -c user.email=333820652+quirq-gates@users.noreply.github.com \
     commit -q -m "swe: $model resolves $res on SWE-bench Verified Mini" \
     -m "Run $(basename "$run_dir"), task containers without network." \
     -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && \
   for i in 1 2 3 4; do git push -q origin main && break; sleep $((2**i)); done) \
   && log "pushed $model: $res"
}

for entry in "${MODELS[@]}"; do
  IFS='|' read -r model svc body <<<"$entry"
  serve "$svc" "$model" || continue
  log "SWE-bench Mini: $model"
  MODEL=$model EXTRA_BODY=$body WORKERS=8 "$HERE/run_swe.sh" > "$HERE/run-$model.log" 2>&1
  run_dir=$(grep -oE "done: .*" "$HERE/run-$model.log" | cut -d' ' -f2)
  if [ -n "$run_dir" ]; then log "$(tail -2 "$HERE/run-$model.log" | head -1)"; publish "$run_dir" "$model"
  else log "$model run failed: $(tail -1 "$HERE/run-$model.log")"; fi
done

serve qwen4-35b-a3b qwen4-35b-a3b
log "ALL DONE"
