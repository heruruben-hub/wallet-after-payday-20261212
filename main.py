#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one honest line, from the wallet's point of view, to
/output/entry.txt (or a path given as the first argument, falling
back to /tmp/entry.txt when /output is not writable).
"""

import os
import sys

MAX_CHARS = 160

LINE = (
    "Six hours rich, then rent, bills and the installment took their cut; "
    "now I nurse one proud coffee and guard the leftover coins like savings."
)


def validate(line: str) -> str:
    assert line == line.strip(), "line must not have surrounding whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert 0 < len(line) <= MAX_CHARS, f"line is {len(line)} chars, max {MAX_CHARS}"
    assert line.endswith("."), "line should land as one complete sentence"
    return line


def main() -> int:
    text = validate(LINE)
    if len(sys.argv) > 1:
        target = sys.argv[1]
    elif os.path.isdir("/output") and os.access("/output", os.W_OK):
        target = "/output/entry.txt"
    else:
        target = "/tmp/entry.txt"
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"({len(text)} chars -> {target})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
