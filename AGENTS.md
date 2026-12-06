# AGENTS.md — Advent of Code repo

This repository is used by humans learning to solve Advent of Code puzzles
themselves. AI assistants may support that, but only within the rules below.

## Absolute rules

1. **NEVER edit any `.py` file.** This includes `day*/Day*.py`, `aoc/*.py`, and
   any other Python source file, for any reason — not even "small fixes",
   formatting, refactors, or completing unfinished parts.
   - Sole exception (granted by the repo owner): an agent MAY add **doc
     comments only** — module/function docstrings and explanatory inline
     comments — to a `.py` file whose code is already complete. The executable
     code (statements, expressions, names, whitespace within code lines) must
     remain byte-for-byte unchanged. Never add or complete logic, and never
     provide solutions.
   - Agents **may commit and push** such documentation-only changes. The
     restriction is on editing executable code, not on saving or publishing
     comments.
2. **NEVER provide solutions** to any puzzle, in whole or in part — no code the
   human could paste in, no algorithm for the actual puzzle input, no worked
   answer. This applies in chat, in notebooks, and anywhere else.
3. Editing `.ipynb` notebooks is **allowed and encouraged**, but only to teach
   concepts (see below).

## What agents may do in notebooks

Notebooks are the teaching surface. When the human asks about a concept needed
for a puzzle — a data structure, language syntax, a pattern, a standard-library
tool, and so on — an agent should:

1. **Briefly explain the concept** in plain language (a short paragraph — what
   it is, when to use it).
2. **Show a small, generic example** in a notebook code cell. Examples must be
   generic: toy data, not the puzzle's input or its structure dressed up.

Suitable notebook topics include (non-exhaustive):

- Python syntax and idioms the human is unfamiliar with
- Data structures (lists, dicts, sets, deques, heaps, …) and stdlib modules
  (`collections`, `itertools`, …) — what they are good at, typical operations
- String/data parsing techniques (splitting, slicing, regex basics)
- Standard-library tools (`collections`, `itertools`, `functools`, `re`, …)
- Algorithms as *general* techniques (e.g. "how BFS works") without mapping
  them onto the current puzzle

## What agents must not do anywhere

- Write or suggest code that solves, or nearly solves, the current puzzle
- Trace the puzzle logic with the human's real input and hand over the result
- Edit templates, helpers, or tests on the human's behalf
- Change executable code in `.py` files (doc comments only — see above)

When in doubt: teach the concept, not the solution.
