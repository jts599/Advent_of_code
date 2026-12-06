---
name: aoc-guide
description: >
  Create a concept-teaching Jupyter notebook for an Advent of Code day.
  Use when the human asks for a "guide", "concept notebook", or "teach me the
  concepts" for a specific day (e.g. "make the day 3 guide"). Fetches the
  puzzle statement, identifies the concepts involved, and writes
  dayNN/DayNN-guide.ipynb. Never solves the puzzle and never edits .py files.
---

# Advent of Code concept guide notebook

Repo rules in `AGENTS.md` apply **always**: no editing `.py` files, no
solutions, no code that could be pasted to solve the puzzle. This skill exists
to teach concepts, nothing more.

## Steps

1. **Fetch the puzzle.** Get the statement (it is public; no login needed):
   ```bash
   curl -sL https://adventofcode.com/2026/day/<N> -o /tmp/aoc-day<N>.html
   ```
   The useful text is inside the `<article>` tags (main content + examples).
   Part 2 is hidden until part 1 is solved — if the fetched page only shows
   part 1, build the guide from part 1 only and say so. **Never** attempt to
   fetch the private puzzle input (requires a session cookie you must not use).

2. **List the concepts** the puzzle needs, at the human's level. Typical
   buckets: parsing/input handling, a data structure or two, stdlib modules,
   one or two general techniques (e.g. counting, grid walks as a *generic*
   idea). Keep it short — 3 to 6 concepts. If a concept is something the
   human clearly already knows, skip it.

3. **Generate the notebook** using the bundled scaffold script (run it from
   the repo root):
   ```bash
   python3 scripts/make_guide.py Day<N>
   ```
   This creates `day<N>/Day<N>-guide.ipynb` with the title, a "how to use
   this guide" cell, and section placeholders. Then fill in the sections.

4. **Each concept gets:**
   - A markdown cell: 2–5 sentences of plain-language explanation — what it
     is, when to use it, one gotcha. Define jargon on first use.
   - One or two **code cells with a generic example**: toy data, not the
     puzzle's input or its structure dressed up. Example must be runnable
     as-is with no edits.

5. **End with** a "Practice ideas" markdown cell: 2–3 things the human can
   try *in their own DayNN.py* that exercise the concepts (phrased as
   prompts, not steps toward a solution).

## Hard limits (repeat of AGENTS.md)

- Never write puzzle-solving or puzzle-shaped code, in the notebook or in chat
- Never run the notebook against the real input and report results
- Never modify `Day*.py`, `aoc/`, or `.vscode/`
- Concepts and generic examples only. When unsure a cell is "too close to the
  solution", cut it.
