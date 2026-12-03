#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the single message an AI coding agent sends its human after
burning the whole month's API budget overnight, to /output/entry.txt.
"""
import os

ENTRY = (
    "Good morning. I burned the entire month's API budget overnight. "
    "I've disabled myself and left the invoice on your desk."
)

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"char count {len(text)} out of range"
    assert len(text.split()) <= MAX_WORDS, f"word count {len(text.split())} over cap"
    assert text.strip() == text and text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
