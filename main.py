#!/usr/bin/env python3
"""Write one original funny line about daily life with AI assistants."""

import os
from pathlib import Path

LINE = (
    'I told my AI assistant "surprise me," so it sent a Tuesday 9:00 '
    'invite: "Surprise (Tentative)," plus a reminder to act surprised.'
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
