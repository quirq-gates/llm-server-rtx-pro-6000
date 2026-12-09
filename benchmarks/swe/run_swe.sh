#!/usr/bin/env bash
# SWE-bench Verified Mini: an agent fixes 50 real GitHub issues and the repos' own tests grade it.
#
#   MODEL=gpt-oss-120b EXTRA_BODY='{"reasoning_effort":"medium"}' ./run_swe.sh
#
# Steps:
#   1. mini-SWE-agent works on each task inside the task's official SWE-bench Docker image, talking to the
#      vLLM server on 127.0.0.1:8000. Its final `git diff` is the prediction.
#   2. The official SWE-bench grader applies each prediction to a fresh container and runs the
#      tests: FAIL_TO_PASS must now pass, PASS_TO_PASS must still pass.
#   3. summarize.py joins both into results.csv, per-task timings and the run README.
#
# Environment:
#   MODEL        served model name (default: whatever the server lists first)
#   EXTRA_BODY   JSON merged into every request, e.g. '{"reasoning_effort":"medium"}' (default {})
#   WORKERS      tasks worked on at once (default 8)
#   SLICE        subset of the 50 tasks, e.g. 0:2 for a smoke test (default: all)
#   STEP_LIMIT   max agent turns per task (default 250, as on swebench.com's bash-only board)
#   MAX_TOKENS   max tokens per model reply (default 16384)
#   MODE         text (default): the model writes exactly one bash command per reply in a fenced
#                ```mswea_bash_command block (swebench_backticks.yaml); works with any server.
#                tools: the model calls a `bash` tool through the API's tool calling, one or more
#                calls per reply (swebench.yaml); the server needs --enable-auto-tool-choice and
#                the model's --tool-call-parser.
#   RUN_LABEL    optional suffix for the results folder name
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
VENV="$HERE/.venv/bin"
# Tasks: the 50 of SWE-bench Verified Mini (MariusHobbhahn/swe-bench-verified-mini, listed in
# mini_ids.txt), read from the official SWE-bench/SWE-bench_Verified, whose rows carry the
# Docker image, test script and log parser the grader needs. The issue text is identical.
DATASET=SWE-bench/SWE-bench_Verified
API=http://127.0.0.1:8000/v1

MODEL=${MODEL:-$(curl -sf $API/models | python3 -c 'import sys,json;print(json.load(sys.stdin)["data"][0]["id"])')}
EXTRA_BODY=${EXTRA_BODY:-{\}}
WORKERS=${WORKERS:-8}
SLICE=${SLICE:-}
STEP_LIMIT=${STEP_LIMIT:-250}
MAX_TOKENS=${MAX_TOKENS:-16384}
MODE=${MODE:-text}
case $MODE in
  text)  BASE_CONFIG=swebench_backticks.yaml; MODEL_CLASS=litellm_textbased ;;
  tools) BASE_CONFIG=swebench.yaml;           MODEL_CLASS=litellm ;;
  *) echo "MODE must be text or tools" >&2; exit 1 ;;
esac
RUN="$(date -u +%Y%m%d-%H%M%S)${RUN_LABEL:+-$RUN_LABEL}"
OUT="$HERE/results/$MODEL/$RUN"
mkdir -p "$OUT"
python3 -c "import sys;ids=open('$HERE/mini_ids.txt').read().split();print('\\n'.join(eval('ids[' + (sys.argv[1] or ':') + ']')))" "$SLICE" > "$OUT/instance_ids.txt"
FILTER="^($(paste -sd'|' "$OUT/instance_ids.txt"))\$"

served=$(curl -sf $API/models | python3 -c 'import sys,json;print(" ".join(m["id"] for m in json.load(sys.stdin)["data"]))')
[[ " $served " == *" $MODEL "* ]] || { echo "server serves '$served', not '$MODEL'" >&2; exit 1; }

# The run's own config: the stock SWE-bench config for this mode plus this server and these limits.
python3 - "$OUT/config.yaml" <<EOF
import json, sys
cfg = {
  "agent": {"step_limit": $STEP_LIMIT, "cost_limit": 0},
  # No network in the task container: otherwise the model can download the real fix
  # (upstream commits, newer releases) instead of writing it.
  "environment": {"run_args": ["--rm", "--network", "none"]},
  "model": {
    "model_class": "$MODEL_CLASS",
    "model_name": "hosted_vllm/$MODEL",
    "cost_tracking": "ignore_errors",
    "model_kwargs": {"api_base": "$API", "api_key": "none", "max_tokens": $MAX_TOKENS,
                     "drop_params": True, "extra_body": json.loads('$EXTRA_BODY')},
  },
}
open(sys.argv[1], "w").write(json.dumps(cfg, indent=2))
EOF

image=$(docker ps --filter publish=8000 --format '{{.Image}}' | head -1)
python3 - "$OUT/meta.json" <<EOF
import json, sys, subprocess
gpu = subprocess.run(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip().splitlines()[0]
json.dump({"benchmark": "swe-bench-verified-mini", "dataset": "$DATASET", "split": "test",
           "model": "$MODEL", "started": "$RUN"[:15], "gpu": gpu, "image": "$image",
           "extra_body": json.loads('$EXTRA_BODY'), "workers": $WORKERS, "slice": "$SLICE" or None, "tasks": $(wc -l < "$OUT/instance_ids.txt"),
           "step_limit": $STEP_LIMIT, "max_tokens": $MAX_TOKENS, "container_network": "none", "mode": "$MODE",
           "agent": "mini-swe-agent $("$VENV/python" -c 'import importlib.metadata as m;print(m.version("mini-swe-agent"))') ($BASE_CONFIG)",
           "grader": "swebench $("$VENV/python" -c 'import importlib.metadata as m;print(m.version("swebench"))')"},
          open(sys.argv[1], "w"), indent=2)
EOF

echo "[$(date -u +%T)] agent: $MODEL ($MODE mode) on $(wc -l < "$OUT/instance_ids.txt") tasks with $WORKERS workers -> $OUT"
start=$(date +%s)
export MSWEA_COST_TRACKING=ignore_errors
"$VENV/mini-extra" swebench --subset "$DATASET" --split test --filter "$FILTER" \
  -w "$WORKERS" -o "$OUT/agent" -c "$BASE_CONFIG" -c "$OUT/config.yaml" \
  > "$OUT/agent.log" 2>&1
sed -i "s#$HOME#~#g" "$OUT/agent.log"   # keep the local home path out of published logs
echo $(( $(date +%s) - start )) > "$OUT/agent_seconds"

echo "[$(date -u +%T)] grading"
start=$(date +%s)
(cd "$OUT" && "$VENV/python" -m swebench.harness.run_evaluation -d "$DATASET" -s test \
  -p agent/preds.json -i $(cat instance_ids.txt) --max_workers "$WORKERS" -id "$RUN" --report_dir grade > grade.log 2>&1)
echo $(( $(date +%s) - start )) > "$OUT/grade_seconds"

"$VENV/python" "$HERE/summarize.py" "$OUT"
echo "[$(date -u +%T)] done: $OUT"
