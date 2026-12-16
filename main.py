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
    """Reject anything that is not a single line under the ceiling.

    The bed only accepts one calm sentence: no blanks, no line
    breaks, nothing longer than the ceiling, and the sculpture
    itself must be named so the excuse keeps its angle.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("blank excuse, the bed insists on words")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the excuse must fit on one line")
    if len(cleaned) > CEILING:
        raise ValueError(f"{len(cleaned)} chars beats the {CEILING} ceiling")
    if "dent" not in cleaned:
        raise ValueError("the excuse must mention the dent")
    return cleaned


def deliver(line: str) -> Path:
    """Drop the excuse into entry.txt inside the output folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    checked = gate(LINE)
    placed = deliver(checked)
    print(f"bed excuse saved to {placed.name} ({len(checked)} chars, gate ok)")


if __name__ == "__main__":
    main()
