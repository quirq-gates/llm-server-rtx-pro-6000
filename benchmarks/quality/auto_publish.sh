#!/usr/bin/env bash
# Publishes each finished MMLU-Pro result (summary.json present) once; stops after the queue ends.
Q=/data/benchmarks/quality
DONE=$Q/published.txt; touch $DONE
echo "results/gpt-oss-20b/mmlu-pro__20261208-114221" >> $DONE; sort -u -o $DONE $DONE
while :; do
  for s in $Q/results/*/mmlu-pro__*/summary.json; do
    [ -f "$s" ] || continue
    d=$(dirname "$s"); rel=${d#$Q/}
    grep -qxF "$rel" $DONE && continue
    sleep 5  # let the driver copy compose.yaml
    [ -f "$d/compose.yaml" ] || continue
    echo "[$(date -u +%T)] publishing $rel"
    if (cd $Q && /data/tools/eval-venv/bin/python publish_eval.py "$rel"); then echo "$rel" >> $DONE; else echo "[$(date -u +%T)] !!! publish failed for $rel"; echo "$rel" >> $DONE.failed; echo "$rel" >> $DONE; fi
  done
  grep -q "ALL DONE" $Q/run_all_mmlu.log && [ "$(ls $Q/results/*/mmlu-pro__*/summary.json | wc -l)" -le "$(wc -l < $DONE)" ] && { echo "[$(date -u +%T)] all published"; exit 0; }
  sleep 30
done
