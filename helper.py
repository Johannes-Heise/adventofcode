"""Shared utilities for the Advent of Code solutions."""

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


def run(day_file: str, parse, *parts) -> None:
    """Parse the day's input once and print the answer of each part in order.

    Pass `__file__`, the day's `parse` function and its part functions, e.g.
    `run(__file__, parse, part1, part2)`.
    """
    data = parse(read_input(day_file))
    for number, part in enumerate(parts, start=1):
        print(f"Part {number}:", part(data))
