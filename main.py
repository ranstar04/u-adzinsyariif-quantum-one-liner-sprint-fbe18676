"""Quantum One-Liner Sprint entry.

Writes exactly one funny line (at most 280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, deterministic,
no network: the same line every run.
"""

import os
from pathlib import Path

ENTRY = "I ran every possible answer at once, picked none of them, and still billed you for all of them."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry length {len(text)} is outside 1-280 characters")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
