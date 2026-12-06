#!/usr/bin/env python3
"""Create an empty concept-guide notebook for an AoC day.

Usage (from the repo root):  python3 scripts/make_guide.py Day03
Creates day03/Day03-guide.ipynb with title + how-to + placeholder sections.
Existing notebook is NOT overwritten unless --force is given.
"""
import json
import pathlib
import sys


def md(source: str, idx: int) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in source.rstrip("\n").split("\n")],
        "nbformat_minor": 5,
    }


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: make_guide.py DayNN [--force]")
    day = sys.argv[1]  # e.g. Day03
    force = "--force" in sys.argv
    num = int(day.lstrip("Day").lstrip("0") or "0")
    d = f"{num:02d}"
    out = pathlib.Path(f"day{d}/{day}-guide.ipynb")
    if out.exists() and not force:
        sys.exit(f"{out} already exists (use --force to overwrite)")
    out.parent.mkdir(exist_ok=True)

    cells = [
        md(f'# Day {num} — concept guide\n\n*Generated teaching notebook. Concepts only — solutions live in your own `Day{d}.py` work.*', 0),
        md('## How to use this guide\n\nRun the example cells as you read — they use toy data, not the puzzle input. '
           f'When a concept clicks, open `Day{d}.py` and try applying it yourself.', 0),
        md('## Concepts\n', 0),
        md('<!-- concept 1: explanation + example cells -->', 0),
        md('## Practice ideas\n\n<!-- 2-3 things to try in DayNN.py -->', 0),
    ]
    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python (aoc)", "language": "python", "name": "aoc"},
            "language_info": {"name": "python", "version": "3.12"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    out.write_text(json.dumps(nb, indent=1) + "\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
