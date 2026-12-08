# Quality: MMLU-Pro (2,000-question sample)

Every model on the board answers the same 2,000 MMLU-Pro questions, served by the same vLLM
setup as the speed tests (`services/<model>/compose.yaml`, copied into each result).

| | |
|---|---|
| Questions | `mmlu_pro_sample2000.jsonl`: 2,000 of the 12,032 test questions of [TIGER-Lab/MMLU-Pro](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro) (MIT licence), split across the 14 subjects in proportion to the full set, seed 20261208 |
| Prompt | the official zero-shot chain-of-thought prompt: think step by step, finish with "the answer is (X)" |
| Grading | letter from "answer is (X)", then "Answer: X", then the last standalone A–J; none found counts as wrong |
| Decoding | temperature 0, up to 8,192 tokens per answer, 256 questions at once |
| Thinking | off (`enable_thinking: false`; Qwen4 `reasoning_effort: none`); gpt-oss at `reasoning_effort: low`, its lowest |
| Range | Wilson 95% interval, about ±2 points at 2,000 questions |

```bash
python run_mmlu_pro.py <served-model-name> results/<model>/mmlu-pro__<ts> --extra-body '{"chat_template_kwargs":{"enable_thinking":false}}' --concurrency 256 --max-tokens 8192
./run_all_mmlu.sh       # every model, one at a time, ends with qwen4-35b-a3b serving
```

Each result folder has `summary.json` (accuracy, 95% range, unparsed, truncated, tokens),
`subjects.csv` (per subject) and `answers.jsonl` (every reply with its reasoning, the parsed letter
and whether it was right). Secret-looking strings are redacted with `../perf/redact_secrets.py`
before commit. `publish_eval.py` is the local helper that copies a result here and to the dashboard;
`auto_publish.sh` runs it on each result as the queue finishes it.

The dashboard's Quality page shows the results:
https://llm-benchmark-dashboard-roan.vercel.app/#/quality
