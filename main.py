#!/usr/bin/env python3
"""Bed excuse remake entry for make.fun.

This time the bed is not a jealous partner. It is an artist
defending its overnight sculpture: a warm dent shaped exactly
like the sleeper, ruined the moment anyone stands up.
"""

import os
from pathlib import Path

LINE = "You can't get up: I spent eight hours sculpting this warm, you-shaped dent, and leaving it now would be vandalism in pajamas."
CEILING = 280


def gate(line: str) -> str:
    """Reject anything that is not a single line under the ceiling."""
    if not line.strip():
        raise ValueError("blank excuse, the bed insists on words")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must fit on one line")
    if len(line) > CEILING:
        raise ValueError(f"{len(line)} chars beats the {CEILING} ceiling")
    return line


def deliver(line: str) -> Path:
    """Drop the excuse into entry.txt inside the output folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    placed = deliver(gate(LINE))
    print(f"bed excuse saved to {placed.name} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
