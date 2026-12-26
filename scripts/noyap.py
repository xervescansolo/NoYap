#!/usr/bin/env python3
"""NoYap tools by nyxora_xd: yap lint + token estimate. Stdlib only."""
import re, sys

FILLER = [
    r"\bgreat question\b", r"\bi'?d be happy to\b", r"\blet me\b", r"\bi'?ll now\b",
    r"\bas an ai\b", r"\bit'?s important to note\b", r"\bin conclusion\b",
    r"\bhope this helps\b", r"\bfeel free to\b", r"\bplease note\b",
    r"\bbasically\b", r"\bactually\b", r"\bjust to clarify\b", r"\bsorry\b",
    r"\bcertainly\b", r"\bof course\b", r"\bhappy to help\b",
]

def lint(text):
    hits = [p for p in FILLER if re.search(p, text, re.I)]
    words = len(text.split())
    sentences = max(1, len(re.findall(r"[.!?]+", text)))
    score = len(hits) * 2 + (1 if words > 120 else 0) + (1 if words / sentences > 25 else 0)
    return {"words": words, "filler_hits": hits, "yap_score": score,
            "verdict": "OK" if score <= 2 else "CUT"}

def tokens(text):
    # Rough estimate: ~4 chars/token English, words as floor.
    return max(len(text.split()), round(len(text) / 4))

if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("lint", "tokens"):
        print('usage: noyap.py lint|tokens "<text>"'); sys.exit(2)
    text = " ".join(sys.argv[2:])
    print(lint(text) if sys.argv[1] == "lint" else tokens(text))
