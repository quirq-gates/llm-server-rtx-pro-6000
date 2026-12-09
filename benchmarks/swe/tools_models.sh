#!/usr/bin/env bash
# SWE-bench Verified Mini in tool-calling mode (MODE=tools) for the models trained on tool calls
# (gpt-oss), after all_models.sh has finished. Each model: its tool-enabled server from servers/,
# a 2-task smoke test, then the full 50, then copy into the llm-server repo and push.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=/data/llm-server
log() { echo "[$(date -u +%T)] $*"; }

until grep -q "ALL DONE" "$HERE/all_models.log"; do sleep 60; done
log "all_models.sh finished; starting tool-calling runs"

# model|compose file|extra request body
MODELS=(
  "gpt-oss-120b|$HERE/servers/gpt-oss-120b-tools/compose.yaml|{\"reasoning_effort\":\"medium\"}"
  "gpt-oss-20b|$HERE/servers/gpt-oss-20b-tools/compose.yaml|{\"reasoning_effort\":\"medium\"}"
)

serve() {  # stop whatever holds port 8000, start compose file $1, wait until it lists model $2
  for c in $(docker ps --filter publish=8000 --format '{{.Names}}'); do
    d=$(docker inspect "$c" --format '{{index .Config.Labels "com.docker.compose.project.working_dir"}}')
    log "stopping $c"; docker compose -f "$d/compose.yaml" down >/dev/null 2>&1 || docker stop "$c" >/dev/null
  done
  log "starting $1"; docker compose -f "$1" up -d >/dev/null 2>&1
  for i in $(seq 240); do
    curl -sf localhost:8000/v1/models 2>/dev/null | grep -q "\"$2\"" && { log "$2 is serving"; return 0; }
    sleep 5
  done
  log "$2 did not come up in 20 min"; return 1
}

has_patch() {  # did any task in run folder $1 submit a non-empty patch?
  python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));sys.exit(0 if any((v.get('model_patch') or '').strip() for v in d.values()) else 1)" "$1/agent/preds.json" 2>/dev/null
}

publish() {
  run_dir=$1; model=$2
  rel=${run_dir#$HERE/}
  mkdir -p "$REPO/benchmarks/swe/$(dirname "$rel")" "$REPO/benchmarks/swe/servers"
  rsync -a "$run_dir/" "$REPO/benchmarks/swe/$rel/"
  rsync -a "$HERE/servers/" "$REPO/benchmarks/swe/servers/"
  cp "$HERE/run_swe.sh" "$HERE/summarize.py" "$REPO/benchmarks/swe/"
  if grep -rqF "$HOME" "$REPO/benchmarks/swe/$rel"; then log "home path found in $rel, not pushing"; return 1; fi
  res=$(python3 -I -c "import json;s=json.load(open('$run_dir/summary.json'));print(f\"{s['resolved']} of {s['tasks']}\")")
  (cd "$REPO" && git add -A benchmarks/swe && \
   git -c user.name=quirq-gates -c user.email=333820652+quirq-gates@users.noreply.github.com \
     commit -q -m "swe: $model resolves $res on SWE-bench Verified Mini (tool calling)" \
     -m "Run $(basename "$run_dir"), MODE=tools, task containers without network." \
     -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && \
   for i in 1 2 3 4; do git push -q origin main && break; sleep $((2**i)); done) \
   && log "pushed $model (tools): $res"
}

for entry in "${MODELS[@]}"; do
  IFS='|' read -r model compose body <<<"$entry"
  serve "$compose" "$model" || continue
  log "smoke test: $model, tools mode, 2 tasks"
  MODE=tools MODEL=$model EXTRA_BODY=$body SLICE=0:2 WORKERS=2 RUN_LABEL=smoke-tools \
    "$HERE/run_swe.sh" > "$HERE/run-$model-tools-smoke.log" 2>&1
  smoke=$(grep -oE "done: .*" "$HERE/run-$model-tools-smoke.log" | cut -d' ' -f2)
  if [ -z "$smoke" ] || ! has_patch "$smoke"; then
    log "$model tools smoke test produced no patch; skipping (see $smoke)"; continue
  fi
  log "smoke ok: $(tail -2 "$HERE/run-$model-tools-smoke.log" | head -1)"
  log "SWE-bench Mini: $model, tools mode"
  MODE=tools MODEL=$model EXTRA_BODY=$body WORKERS=8 "$HERE/run_swe.sh" > "$HERE/run-$model-tools.log" 2>&1
  run_dir=$(grep -oE "done: .*" "$HERE/run-$model-tools.log" | cut -d' ' -f2)
  if [ -n "$run_dir" ]; then log "$(tail -2 "$HERE/run-$model-tools.log" | head -1)"; publish "$run_dir" "$model"
  else log "$model tools run failed: $(tail -1 "$HERE/run-$model-tools.log")"; fi
done

serve /data/services/qwen4-35b-a3b/compose.yaml qwen4-35b-a3b
log "TOOLS DONE"
