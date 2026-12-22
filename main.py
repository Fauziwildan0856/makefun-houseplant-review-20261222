#!/usr/bin/env python3
"""Probation, Per the Cactus — make.fun entry writer.

Writes the houseplant performance review to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) and verifies it by reading it back.
Stdlib only.
"""

import os
import sys

ENTRY = (
    "Performance review: Watering 2/5 (14 dry days), light 1/5, "
    "apologies to my yellow leaf 5/5. Rating: probation; "
    "the cactus has already applied for your job."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry length {len(ENTRY)} outside 1-200 gate", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip() or any(c in ENTRY for c in "\n\r\t"):
        print("entry has edge whitespace, newline, carriage return, or tab", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(out_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 200:
        print("written entry outside gate", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
