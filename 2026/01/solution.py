import sys
from collections import Counter
from math import prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from helper import read_input  # noqa: E402


def parse(text: str) -> list[int]:
    return [int(line) for line in text.split()]


def part1(ids: list[int]) -> int:
    return prod(id_ for id_, _ in Counter(ids).most_common(3))


def part2(ids: list[int]) -> int:
    return prod(id_ for id_, _ in Counter(ids).most_common()[-3:])


if __name__ == "__main__":
    ids = parse(read_input(__file__))
    print("Part 1:", part1(ids))
    print("Part 2:", part2(ids))
