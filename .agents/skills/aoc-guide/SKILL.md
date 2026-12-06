---
name: aoc-guide
description: >
  Create a beginner-level "toolbox" Jupyter notebook for an Advent of Code
  day. Use when the human asks for a "guide", "concept notebook", or
  "toolbox" for a specific day (e.g. "make the day 3 guide"). Fetches the
  puzzle statement, identifies the basic Python concepts involved, and
  writes dayNN/DayNN-guide.ipynb. Never solves the puzzle, never edits .py
  files, never uses shortcut one-liners — this is a learn-to-code exercise.
---

# Advent of Code toolbox notebook

Repo rules in `AGENTS.md` apply **always**: no editing `.py` files, no
solutions, no code that could be pasted to solve the puzzle.

## Audience (be explicit about this)

The reader is a **beginner learning to code from scratch**. This applies
regardless of who is running pi or who asks — pitch every explanation and
example at someone who has just met variables, `print`, `if`, and loops:

- Explain what a variable, function call, or data structure *is* before using it
- Prefer the most explicit, obvious code over the cleverest
- Define every term of jargon on first use
- One idea per cell; small steps

## The toolbox philosophy

A guide is a **toolbox**: the collection of basic tools the reader will need
to *build the solution themselves later*. Typical tools for a day:

- Variables and assignment; number vs string types
- `print()` and f-strings for inspecting values
- `if` / `elif` / `else`
- Loops (`for` over a list, `range()`; `while` when relevant)
- Lists: indexing, `append`, `len`
- Dictionaries: what they are, lookups, counting with `if key in dict`
- Strings: iteration, `split`, slicing, comparison
- Reading simple file layout / input format ideas (generic)

Choose **the 3–6 concepts the puzzle genuinely needs at this basic level** —
e.g. day 1 is likely variables, loops, lists/dicts, printing. If concept
clearly beyond basics would normally be the "easy" answer (see forbidden
list), teach the explicit basic version of it instead.

## Forbidden in notebooks (repeat them in the guide's intro cell)

These are learn-to-code exercises. Do **not** use or teach:

- `collections.Counter`, `heapq.nlargest`/`nsmallest`, `itertools` combos and
  similar one-liner shortcuts — even when they are the natural answer
- Comprehensions as the primary way to show a transform (an explicit `for`
  loop comes first; a comprehension may appear as an aside only if simple)
- `zip`, `enumerate`, `dict.get` tricks, sorting key-functions, lambdas —
  only if genuinely unavoidable, and then with heavy explanation
- Any third-party library (stdlib basics only)
- Anything puzzle-shaped: the examples must be toy data unrelated to the
  puzzle input

The point: the reader should be able to *recognize* each tool and *write it
themselves* with confidence, not marvel at a clever one-liner.

## Steps

1. **Fetch the puzzle.** Get the statement (it is public; no login needed):
   ```bash
   curl -sL https://adventofcode.com/2026/day/<N> -o /tmp/aoc-day<N>.html
   ```
   The useful text is inside the `<article>` tags (main content + examples).
   Part 2 is hidden until part 1 is solved — if the fetched page only shows
   part 1, build the guide from part 1 only and say so. **Never** attempt to
   fetch the private puzzle input (requires a session cookie you must not use).

2. **List the concepts** (toolbox items) per the Audience and Toolbox
   sections above; 3–6 of them.

3. **Generate the notebook** using the bundled scaffold script (run it from
   the repo root):
   ```bash
   python3 scripts/make_guide.py Day<N>
   ```
   This creates `day<N>/Day<N>-guide.ipynb` with the title, an intro cell
   that already states the rules, and empty toolbox sections. Then fill
   them in.

4. **Each tool gets:**
   - A markdown cell: 2–5 sentences of plain language — what it is, when you
     reach for it, one gotcha. Define jargon on first use.
   - One or two **code cells with a generic example**: toy data, runnable
     as-is, explicit style (no shortcuts from the forbidden list).

5. The scaffold's last section is already correct — do not add a "practice"
   or "homework" section; the human writes their own `DayNN.py` solution.

## Hard limits (repeat of AGENTS.md)

- Never write puzzle-solving or puzzle-shaped code, in the notebook or in chat
- Never run the notebook against the real input and report results
- Never modify `Day*.py`, `aoc/`, or `.vscode/`
- Concepts and generic examples only. When unsure a cell is "too close to the
  solution", cut it.
