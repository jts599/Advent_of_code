"""Advent of Code input reading.

Usage from any Day script:

    from aoc import read_lines

    lines = read_lines("Day01-input.txt")
"""

import inspect
from pathlib import Path


def read_lines(name: str) -> list[str]:
    """Read a file by name and return its lines as a list of strings.

    The file is separated by newlines; the trailing newline at the end of the
    file does not produce an extra (empty) entry.

    If `name` is a plain filename (not a path), it is looked up in the
    directory of the script that called this function first, then relative
    to the current working directory.
    """
    path = Path(name)
    if not path.is_file() and not path.is_absolute():
        caller_dir = _caller_dir()
        candidate = caller_dir / name
        if candidate.is_file():
            path = candidate
    if not path.is_file():
        searched = [Path(name).resolve(),
                    (_caller_dir() / name) if not path.is_absolute() else "(absolute path)"]
        raise FileNotFoundError(
            f"input file {name!r} not found; searched: "
            + ", ".join(str(s) for s in searched)
        )
    return path.read_text(encoding="utf-8").splitlines()


def _caller_dir() -> Path:
    """Directory of the script that called read_lines (skipping this module)."""
    frame = inspect.stack()[2]
    return Path(frame.filename).resolve().parent
