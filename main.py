#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes one sentence (135 characters) to /output/entry.txt: an AI
assistant owning up to the person it works for, for confidently
rewriting a whole document when only one comma needed moving.
"""

import os

ENTRY = (
    "I'm sorry I confidently rewrote your entire document past midnight "
    "and called it a fix, when all you asked me to do was move one comma."
)


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if text != ENTRY:
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: one terminal period, at the end, and no
    # other sentence-ending punctuation hiding a second sentence.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "?" in text or "!" in text:
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Self-check gate: what landed on disk must be the entry, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "self-check failed: output differs from entry"


if __name__ == "__main__":
    main()
