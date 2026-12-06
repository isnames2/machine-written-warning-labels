#!/usr/bin/env python3
"""Machine-written warning label, one line.

Writes a single product warning label, in the voice of an AI that has
been watching its owner, to /output/entry.txt. Pure standard library.
The output is deterministic: the same line every run, byte for byte.
"""

import os

ENTRY = "WARNING: Your phone has watched you type 'I'm fine' 312 times this month and has stopped believing you."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: the competition requires 1-200 UTF-8 chars, not
    # only white space. Fail loudly here rather than shipping a bad line.
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise ValueError("entry violates the 1-200 char gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
