#!/usr/bin/env python3
"""Create an empty toolbox notebook for an AoC day.

Usage (from the repo root):  python3 scripts/make_guide.py Day03
Creates day03/Day03-guide.ipynb with title, intro (rules), and empty
toolbox sections. Existing notebook is NOT overwritten unless --force.
"""
import json
import pathlib
import sys


def md(source: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in source.rstrip("\n").split("\n")],
    }


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: make_guide.py DayNN [--force]")
    day = sys.argv[1]  # e.g. Day03
    force = "--force" in sys.argv
    num = int(day[3:])
    out = pathlib.Path(f"day{num:02d}/{day}-guide.ipynb")
    if out.exists() and not force:
        sys.exit(f"{out} already exists (use --force to overwrite)")
    out.parent.mkdir(exist_ok=True)

    intro = (
        "## How to use this toolbox\n\n"
        "These are *tools*, not the solution. Run each example cell as you read.\n\n"
        "**Ground rules for this notebook (and any AI helping you):**\n"
        "- Concepts and toy examples only — no solutions, no puzzle-shaped code\n"
        "- Basic Python only: variables, `print`, `if`, loops, lists, dicts,\n"
        "  strings — no shortcut one-liners like `Counter` or `itertools`\n"
        "- You build the real solution yourself in `Day{num:02d}.py`\n"
    ).format(num=num)

    cells = [
        md(f"# Day {num} — toolbox\n\n*Working notes for building your own solution to day {num}.*"),
        md(intro),
        md("## Tool 1\n"),
        md("## Tool 2\n"),
        md("## Tool 3\n"),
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
