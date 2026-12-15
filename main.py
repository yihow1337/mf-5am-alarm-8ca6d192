#!/usr/bin/env python3
"""Write this entry's alarm clock text to the competition output directory.

entry.txt beside this file is the single source of truth, so the repo and the
artifact can never drift. Nothing here is random, timed or networked: every
run writes the same bytes.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def read_line() -> str:
    """Return the entry text: one line, no surrounding whitespace."""
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as fh:
        line = fh.read().strip()
    # The gate: UTF-8, 1-140 characters, not blank. The task: one line
    # ending with a period.
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line and line.endswith(".")
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(read_line() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
