import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from helper import read_input  # noqa: E402

COLORS = "roygbv"


def distance(pos: int, target: int) -> int:
    """Distance from waypoint color `pos` to the next waypoint of color `target` (1..6)."""
    return (target - pos - 1) % len(COLORS) + 1


def parse(text: str) -> str:
    return text.strip()


def part1(program: str) -> int:
    pos = 0  # index into COLORS; the robot starts on red
    total = 0
    for color in program:
        target = COLORS.index(color)
        total += distance(pos, target)
        pos = target
    return total


def part2(program: str) -> int:
    # Greedy: always use the remaining color that moves the robot furthest.
    # Each color gives a different distance, so there are never ties.
    remaining = Counter(COLORS.index(c) for c in program)
    pos = 0
    total = 0
    for _ in program:
        target = max((t for t, n in remaining.items() if n), key=lambda t: distance(pos, t))
        remaining[target] -= 1
        total += distance(pos, target)
        pos = target
    return total


if __name__ == "__main__":
    program = parse(read_input(__file__))
    print("Part 1:", part1(program))
    print("Part 2:", part2(program))
