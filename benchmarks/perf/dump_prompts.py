"""Write the exact prompts `vllm bench serve` samples for one benchmark step.

Runs inside the vLLM image (same code that sampled the prompts), taking the very same
`bench serve` arguments, so the seed and dataset settings select the same requests:

  vllm-image$ python3 dump_prompts.py OUT.jsonl -- <the bench serve arguments>

Each line: {"i": request index, "prompt": text, "prompt_tokens": n, "max_output_tokens": n}.
For the random-token datasets the prompt is random tokens; vLLM then trims or pads it against the
server's tokenizer to the exact length, so the text here can differ from what was sent by a few
tokens at the edges. Those prompts are large, so only a short excerpt is written (see --excerpt).
"""
import json, sys
from vllm.benchmarks import serve
from vllm.benchmarks.datasets import get_samples
from vllm.utils.argparse_utils import FlexibleArgumentParser

out = sys.argv[1]
bench_args = sys.argv[sys.argv.index("--") + 1:]
excerpt = None
if "--excerpt" in sys.argv[2:sys.argv.index("--")]:
    excerpt = int(sys.argv[sys.argv.index("--excerpt") + 1])

parser = FlexibleArgumentParser()
serve.add_cli_args(parser)
args = parser.parse_args(bench_args)
tokenizer = serve.get_tokenizer(args.tokenizer, tokenizer_mode=args.tokenizer_mode,
                                trust_remote_code=args.trust_remote_code)
samples = get_samples(args, tokenizer)
with open(out, "w") as f:
    for i, s in enumerate(samples):
        p = s.prompt if isinstance(s.prompt, str) else tokenizer.decode(s.prompt)
        row = {"i": i, "prompt_tokens": s.prompt_len, "max_output_tokens": s.expected_output_len}
        if excerpt:
            row["prompt_excerpt"] = p[:excerpt]
        else:
            row["prompt"] = p
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
print(f"{len(samples)} prompts -> {out}")
