#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — make.fun bounty entry.

Writes one line of text: the funniest excuse a smart fridge gives at 2 AM
when all the snacks are gone. The program writes the line to
/output/entry.txt, exactly as the program/v1 harness requires.
"""

import os

ENTRY = "I ate the snacks at 2 AM and blamed the power cut. Sorry."


def main() -> None:
    # Self-check against the sealed gate: 1-100 chars, at most 15 words.
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    assert 1 <= len(words) <= 15, "entry must be at most 15 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
