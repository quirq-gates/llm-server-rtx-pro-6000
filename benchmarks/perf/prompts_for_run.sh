#!/usr/bin/env bash
# Rebuild prompts/<step>.jsonl and steps.tsv for a results folder made before run_perf.sh saved them.
# Every step's prompts follow from its seed and arguments, so they are the ones that run sent.
# Seeds were given in run order from 1001: users steps (fewest users first), then context, then
# longdocs, which is the order of the result files sorted by name within each test.
#
#   TOKENIZER=... IMAGE=... EXTRA_BODY='...' prompts_for_run.sh <results-dir>
set -euo pipefail
RUN=$(cd "$1" && pwd)
MODEL=$(python3 -c "import json,sys;print(json.load(open('$RUN/meta.json'))['model'])")
: "${TOKENIZER:?}" "${IMAGE:?}" "${EXTRA_BODY:?}"
BASE=http://127.0.0.1:8000
mkdir -p "$RUN/prompts"
printf 'step\ttest\tseed\tstarted\tended\tcommand\n' > "$RUN/steps.tsv"
SEED=1000
for test in users context longdocs; do
  for f in $(ls "$RUN"/${test}_*.json | sort); do
    step=$(basename "$f" .json); SEED=$((SEED + 1))
    n=$(python3 -c "import json;print(json.load(open('$f'))['num_prompts'])")
    case $test in
      users) c=$((10#${step#users_c}))
        args=(--backend openai-chat --endpoint /v1/chat/completions --extra-body "$EXTRA_BODY"
          --dataset-name sharegpt --dataset-path /bench/datasets/ShareGPT_V3_unfiltered_cleaned_split.json
          --num-prompts "$n" --max-concurrency "$c") ;;
      context) L=$((10#${step#context_}))
        args=(--backend openai --endpoint /v1/completions --dataset-name random --random-input-len "$L"
          --random-output-len 256 --random-range-ratio 0 --ignore-eos --num-prompts "$n" --max-concurrency 1 --num-warmups 0) ;;
      longdocs) c=$((10#${step#longdocs_c}))
        args=(--backend openai --endpoint /v1/completions --dataset-name random --random-input-len 32768
          --random-output-len 512 --random-range-ratio 0 --ignore-eos --num-prompts "$n" --max-concurrency "$c") ;;
    esac
    common=(--base-url $BASE --model "$MODEL" --tokenizer /tokenizer --trust-remote-code --seed $SEED "${args[@]}")
    ex=(); [ "$test" != users ] && ex=(--excerpt 400)
    docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v /data/benchmarks:/bench -v "$(dirname "$0")":/perf:ro \
      -v "$RUN":/run -v "$TOKENIZER":/tokenizer:ro --entrypoint python3 "$IMAGE" /perf/dump_prompts.py \
      "/run/prompts/$step.jsonl" "${ex[@]}" -- "${common[@]}" 2>/dev/null | tail -1 | sed "s/^/$step: /"
    ended=$(python3 -c "import json,datetime;d=json.load(open('$f'))['date'];print(datetime.datetime.strptime(d,'%Y%m%d-%H%M%S').strftime('%Y-%m-%dT%H:%M:%SZ'))")
    printf '%s\t%s\t%s\t%s\t%s\tvllm bench serve %s\n' "$step" "$test" "$SEED" "-" "$ended" \
      "$(printf '%q ' "${common[@]}" --percentile-metrics ttft,tpot,itl,e2el --metric-percentiles 50,90,99 --save-result)" >> "$RUN/steps.tsv"
  done
done
