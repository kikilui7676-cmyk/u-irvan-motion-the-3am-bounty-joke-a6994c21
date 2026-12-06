#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am to
$MAKEFUN_OUTPUT_DIR/entry.txt (defaults to ./output/entry.txt).
"""

import os
import sys

LINE = "At 3am my agent submitted a joke to win $2 \u2014 the joke being it billed me $5 to write it."


def check_line(line):
    # The sealed scorer's gate: UTF-8 text, 1 to 140 characters, one line.
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 140:
        raise ValueError("entry exceeds 140 characters: %d" % len(line))


def main():
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt does not match the entry line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
