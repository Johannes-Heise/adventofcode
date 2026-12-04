import sys
from collections import Counter
from math import prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from helper import run  # noqa: E402


def parse(text: str) -> list[int]:
    return [int(line) for line in text.split()]


def part1(ids: list[int]) -> int:
    return prod(id_ for id_, _ in Counter(ids).most_common(3))


def part2(ids: list[int]) -> int:
    return prod(id_ for id_, _ in Counter(ids).most_common()[-3:])


if __name__ == "__main__":
    run(__file__, parse, part1, part2)
