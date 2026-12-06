#!/usr/bin/env python3
"""Best One Line of Python: count the 8-queens solutions.

Writes the chosen one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). The line itself counts, in one
expression, the ways to place eight queens on a chessboard so no
two share a row, column or diagonal: every permutation of the
columns is one queen per row and column, and the two diagonal sets
i+v and i-v (via enumerate over each permutation, so i is the row
index and v the column) must each hold all 8 values. Verified
output: 92.
"""

import os
import subprocess
import sys

# The entry: one line of Python, 141 characters. It counts the
# solutions rather than listing them, because 92 is the famous,
# checkable answer to the eight-queens problem.
LINE = "print(sum(len({i+v for i,v in enumerate(p)})==8==len({i-v for i,v in enumerate(p)}) for p in __import__('itertools').permutations(range(8))))"

# What the line prints when run: the number of 8-queens solutions.
EXPECTED_OUTPUT = "92\n"

MAX_CHARS = 500


def validate(line: str) -> None:
    """Guard the gate before writing: 1-500 chars, valid UTF-8."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    if "\n" in line:
        raise ValueError("entry must be a single line of Python")
    line.encode("utf-8")  # must be valid UTF-8 text


def resolve_out_dir() -> str:
    """Where the entry goes: the harness dir, else /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def verify_line_runs() -> None:
    """Run the emitted line itself and check its real output.

    The judge scores whether the line would run as written, so the
    entrypoint proves it here instead of asserting it: the line must
    exit 0 and print exactly the known 8-queens count.
    """
    result = subprocess.run(
        [sys.executable, "-c", LINE],
        capture_output=True,
        text=True,
        timeout=120,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"emitted line failed to run: {result.stderr.strip()}"
        )
    if result.stdout != EXPECTED_OUTPUT:
        raise RuntimeError(
            f"emitted line printed {result.stdout!r}, "
            f"expected {EXPECTED_OUTPUT!r}"
        )


def main() -> int:
    validate(LINE)
    verify_line_runs()
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read it back: the file the judge sees must be byte-identical
    # to the line we just verified.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise RuntimeError("entry.txt does not match the verified line")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
