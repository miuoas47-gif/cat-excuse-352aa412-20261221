#!/usr/bin/env python3
"""Write one unapologetic cat excuse to entry.txt.

The program is deliberately deterministic: every run writes exactly the
same single English line, in the cat's own voice, with no arguments and
no input. The output directory comes from MAKEFUN_OUTPUT_DIR when set
and falls back to /output, matching the program/v1 harness.
"""

import os
from pathlib import Path

# The excuse blames the human's placement, not gravity: the object was
# parked inches from the edge, in the cat's patrol route, during its
# scheduled chaos — so the knock was delegated, not accidental.
LINE = (
    "You parked it three inches from the edge, dead center of my patrol "
    "route, during my scheduled 4 p.m. chaos — that wasn't an accident, "
    "that was delegation."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the one-line spec."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain a link")
    return line


def main() -> int:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
