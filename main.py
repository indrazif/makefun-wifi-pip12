#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping — Pip entry.

Writes the router's one-line excuse to /output/entry.txt.
"""
import os
import sys
from pathlib import Path

LINE = (
    "I didn't drop, I intervened: you were three letters into 'love you' in the work "
    "group chat, and somebody in this house had to pull the plug."
)

LIMIT = 200


def main() -> None:
    # The gate: UTF-8, one line, 1..200 characters, no links.
    if "\n" in LINE or "http" in LINE.lower() or not LINE.strip() or len(LINE) > LIMIT:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars -> {target}")


if __name__ == "__main__":
    main()
