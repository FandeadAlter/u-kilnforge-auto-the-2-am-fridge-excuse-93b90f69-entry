#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — one line from a smart fridge with empty shelves.

The fridge is not confessing; it is informing on whoever emptied it.
The excuse is a single line that must satisfy the bounty gates:

- fewer than 15 words (this line uses 11), and
- between 1 and 100 characters, inclusive.

Those gates are checked in code before anything is written, so an
accidental edit to the line fails loudly instead of silently
producing an invalid entry.

Writes the excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set, for local runs).
"""

import os

LINE = "Someone ate everything at 1:58. I have footage, and no loyalty."

MAX_WORDS_EXCLUSIVE = 15  # gate: strictly under 15 words
MIN_CHARS = 1
MAX_CHARS = 100


def validate(line: str) -> None:
    """Raise ValueError if *line* breaks the word or length gates."""
    word_count = len(line.split())
    if word_count >= MAX_WORDS_EXCLUSIVE:
        raise ValueError(
            f"excuse must be under {MAX_WORDS_EXCLUSIVE} words, got {word_count}"
        )
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"excuse must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")


def output_path() -> str:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR locally, else /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def write_entry(line: str, path: str) -> None:
    """Validate *line*, then write it to *path* with one trailing newline."""
    validate(line)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main() -> None:
    write_entry(LINE, output_path())


if __name__ == "__main__":
    main()
