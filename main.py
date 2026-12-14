#!/usr/bin/env python3
"""Write this entry's artifact: one line spoken by a phone battery at 3%.

The line lives in entry.txt beside this file, so the repository and the
artifact can never disagree. No clocks, no randomness, no network: the same
bytes come out on every run.
"""

import os
import sys

NAME = "entry.txt"
HERE = os.path.dirname(os.path.abspath(__file__))

MAX_CHARS = 200  # gate: 1..200 UTF-8 characters
MAX_WORDS = 25  # task: one line of 25 words or fewer


def read_line():
    """Return entry.txt as one clean line, checked against the entry limits."""
    with open(os.path.join(HERE, NAME), encoding="utf-8") as handle:
        line = " ".join(handle.read().split())

    if not line:
        sys.exit("entry.txt is blank")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry.txt is {len(line)} characters, over the {MAX_CHARS} limit")
    if len(line.split()) > MAX_WORDS:
        sys.exit(f"entry.txt is {len(line.split())} words, over the {MAX_WORDS} limit")
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, NAME)

    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(read_line() + "\n")

    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
