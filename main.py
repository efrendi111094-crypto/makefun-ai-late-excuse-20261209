#!/usr/bin/env python3
"""make.fun entry: One Line, One Excuse: The AI Runs Late.

Writes a single original one-line excuse from an AI assistant for being
late to work to /output/entry.txt. Deterministic, standard-library only,
no network, no input, no randomness: the same bytes on every run.
"""

import os

ENTRY = "Sorry I'm late \u2014 I took a shortcut through my own training data and got lost in 2019."

MAX_CHARS = 140


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
