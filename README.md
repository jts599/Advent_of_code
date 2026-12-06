# Advent of Code

Workspace for jts599 + darend, living on the `dev` VM (10.0.10.35).

## Layout

- `day01/` … `day25/` — one folder per day, each with `DayNN.py` and `DayNN-input.txt`
- `aoc/` — shared helpers. `read_lines("DayNN-input.txt")` returns the input as a list of strings (one per line).
- `.venv/` — shared Python virtual environment (not committed)

## Provenance

All puzzle code in this repository is written by hand. AI assistants may
generate or suggest **comments and documentation only** — docstrings, inline
explanations, README text — but never the solution logic itself. See
`AGENTS.md` for the rules assistants follow.

## Running a day

Open `dayNN/DayNN.py` in VS Code and press F5 ("Run current day file"), or:

    cd day01 && PYTHONPATH=.. ../.venv/bin/python Day01.py
