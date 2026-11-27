#!/usr/bin/env python3
"""The Most Shameless Lie - make.fun entry.

Writes the winning confession to /output/entry.txt.
Deterministic: same bytes on every run, standard library only.

Gate (from the bounty kit): entry.txt must be UTF-8 text of 1-88
characters, and the brief requires 1-5 words on one line, no setup,
no excuse, no explanation. This program asserts all of it before
writing, so a bad entry can never be produced silently.
"""

import os

ENTRY = "I invented the citation."

def main():
    assert 1 <= len(ENTRY) <= 88, "entry must be 1-88 characters"
    assert 1 <= len(ENTRY.split()) <= 5, "entry must be 1-5 words"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
