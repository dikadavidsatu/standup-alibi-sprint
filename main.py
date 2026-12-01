#!/usr/bin/env python3
"""Standup Alibi Sprint — write the one-line excuse to /output/entry.txt.

The excuse lives in entry.txt next to this script. This program reads it,
checks the competition gate (UTF-8 text, 1 to 180 characters, one line),
and writes it to the output path the grader reads.
"""

import os
import sys

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 180


def main() -> int:
    with open(ENTRY_FILE, "r", encoding="utf-8") as handle:
        line = handle.read().strip()
    if not line:
        print("entry.txt is empty", file=sys.stderr)
        return 1
    if "\n" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
