#!/usr/bin/env python3
"""Replace credential-shaped strings with [REDACTED] in results folders before they are published.

  python3 redact_secrets.py <results-dir> [...]      # edits files in place, prints what it changed

The users test sends real ShareGPT conversations, and a few of them contain API keys and tokens
people pasted into chats (GitHub, Mapbox, OpenAI, AWS, Slack, Google, Discord, Stripe, Telegram, SendGrid, Twilio,
Hugging Face, npm, private keys). They reach the
prompts, the answers and the vllm bench result files. Token counts and timings are unaffected:
only the published text is changed, never what was sent during the run.
"""
import os, re, sys

PATTERNS = [
    r"gh[pousr](?:\\\\)*_[A-Za-z0-9]{30,}", r"github_pat_[A-Za-z0-9_]{40,}",   # GitHub (also with an escaped _)
    r"\b[sp]k\.eyJ[A-Za-z0-9._-]{20,}",                                    # Mapbox
    r"(?<![A-Za-z0-9_-])sk-(?:proj-|ant-)?(?=[A-Za-z0-9_-]*\d)[A-Za-z0-9_-]{20,}",  # OpenAI / Anthropic style
    r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",                                       # AWS access key id
    r"\bxox[abposr]-[A-Za-z0-9-]{10,}",                                     # Slack
    r"\bAIza[0-9A-Za-z_-]{35}",                                             # Google API key
    r"\b[MNO][A-Za-z0-9_-]{22,27}\.[A-Za-z0-9_-]{5,7}\.[A-Za-z0-9_-]{25,40}\b",  # Discord bot token
    r"\b[sr]k_(?:live|test)_[A-Za-z0-9]{20,}",                             # Stripe
    r"\b\d{8,10}:AA[A-Za-z0-9_-]{33}\b",                                    # Telegram bot token
    r"\bSG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}\b",                       # SendGrid
    r"\bSK[0-9a-f]{32}\b",                                                  # Twilio API key
    r"\bhf_[A-Za-z]{34}\b",                                                 # Hugging Face
    r"\bnpm_[A-Za-z0-9]{36}\b",                                             # npm
    # a private key with its body: the header, then 100 to 8,000 base64 characters and (escaped) line breaks
    r"-----BEGIN [A-Z ]{0,20}PRIVATE KEY-----(?:\\\\n|\\n|\n|[A-Za-z0-9+/= ]){100,8000}(?:-----END [A-Z ]{0,20}PRIVATE KEY-----)?",
]
RX = re.compile("|".join(f"(?:{p})" for p in PATTERNS))

total = 0
for root in sys.argv[1:]:
    for dp, _, files in os.walk(root):
        for f in files:
            if not f.endswith((".json", ".jsonl", ".csv", ".log", ".md")):
                continue
            p = os.path.join(dp, f)
            s = open(p, encoding="utf-8", errors="surrogateescape").read()
            n = len(RX.findall(s))
            if n:
                s = RX.sub("[REDACTED]", s)
                open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
                print(f"{p}: {n}")
                total += n
print(f"redacted {total} string(s)")
