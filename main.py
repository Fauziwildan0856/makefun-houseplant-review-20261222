#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Houseplant Writes Your Performance Review.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then reads it back and validates the 1-200 character, single-line gate.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Performance review: Watering 2/5 (14 dry days), light 1/5, "
    "apologies to my yellow leaf 5/5. Rating: probation; "
    "the cactus has already applied for your job."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} characters"
        )


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise ValueError("read-back mismatch: entry.txt differs from ENTRY")
    validate(written)

    print(f"wrote {entry_path} ({len(written)} characters)")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
