#!/usr/bin/env python3
"""Add one results folder to the leaderboard repo: copies summary CSVs and writes meta.json.
  add_to_dashboard.py <results-dir> <info.json> <llm-server commit sha>
info.json: {"model": {...}, "settings": [...], "tests": "...", "notes": {...}}"""
import json, os, shutil, sys
run, info, sha = sys.argv[1].rstrip('/'), json.load(open(sys.argv[2])), sys.argv[3]
model, ts = run.split('/')[-2], run.split('/')[-1]
rm = json.load(open(run + '/meta.json'))
rid = f'{model}__{ts}'
out = f'/data/repos/llm-benchmark-dashboard/runs/{rid}'
os.makedirs(out, exist_ok=True)
for f in ['users', 'context', 'longdocs', 'timeline']:
    shutil.copy(f'{run}/summary/{f}.csv', out)
meta = {"run_id": rid, "date": rm["started"], "model": info["model"],
        "hardware": "1× NVIDIA RTX PRO 6000 Blackwell, 96 GB", "engine": "vLLM 0.34 (vllm/vllm-openai:latest)",
        "settings": info["settings"], "tests": info["tests"],
        "source": f"https://github.com/quirq-gates/llm-server-rtx-pro-6000/tree/{sha}/benchmarks/perf/results/{model}/{ts}",
        "notes": info["notes"]}
with open(out + '/meta.json', 'w') as fh:
    json.dump(meta, fh, indent=2, ensure_ascii=False); fh.write('\n')
print('wrote', out)
