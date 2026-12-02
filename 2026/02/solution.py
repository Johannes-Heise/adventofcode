import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from helper import read_input  # noqa: E402

COLORS = "roygbv"


def parse(text: str) -> str:
    return text.strip()


def part1(program: str) -> int:
    pos = 0  # index into COLORS; the robot starts on red
    total = 0
    for color in program:
        target = COLORS.index(color)
        # Distance to the *next* waypoint of that color: 1..6, never 0.
        step = (target - pos - 1) % len(COLORS) + 1
        total += step
        pos = target
    return total


if __name__ == "__main__":
    program = parse(read_input(__file__))
    print("Part 1:", part1(program))
