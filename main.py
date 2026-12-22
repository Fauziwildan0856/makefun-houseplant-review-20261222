#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Houseplant Writes Your Performance Review.

Writes the final one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and verifies it by reading it back.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Performance review: Watering 2/5 (14 dry days), light 1/5, "
    "apologies to my yellow leaf 5/5. Rating: probation; "
    "the cactus has already applied for your job."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text: str) -> None:
    """Raise ValueError if the entry violates the gate rules."""
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"entry length {len(text)} outside {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain consecutive spaces")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")

    read_back = output_path.read_text(encoding="utf-8")
    if read_back != ENTRY:
        print("verification failed: read-back mismatch", file=sys.stderr)
        return 1
    validate(read_back)

    print(f"wrote {output_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
