#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — one line from a smart fridge with empty shelves.

Writes the excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set, for local runs).
"""

import os

LINE = "Someone ate everything at 1:58. I have footage, and no loyalty."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
