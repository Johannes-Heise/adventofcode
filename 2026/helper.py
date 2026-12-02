"""Shared utilities for the Advent of Code 2026 solutions."""

import sys
from pathlib import Path


def read_input(day_file: str) -> str:
    """Return the puzzle input for the day whose solution lives at `day_file`.

    Reads the file given as the first command-line argument if there is one,
    otherwise the `input` file next to the solution. Pass `__file__`.
    """
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    else:
        path = Path(day_file).resolve().parent / "input"
    return path.read_text()
