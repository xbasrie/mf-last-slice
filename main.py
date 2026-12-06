#!/usr/bin/env python3
"""Last Slice, One Line.

Writes one line in the voice of the last slice of pizza left in the box
that nobody took, to <output>/entry.txt.

The gate wants UTF-8 text of 1 to 140 characters, so the line is kept
short on purpose and checked before it is written.
"""

import os
import sys

LINE = (
    "Three nights in this box, and the fridge light has started "
    "introducing me to the leftovers as the one nobody wanted."
)

MAX_CHARS = 140


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("line must be a single non-blank line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # Plain readable file; never touch the output directory's mode.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
