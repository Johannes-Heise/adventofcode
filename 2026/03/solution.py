import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from helper import run  # noqa: E402


def parse(text: str) -> set[tuple[int, int]]:
    return {
        (r, c)
        for r, line in enumerate(text.split())
        for c, ch in enumerate(line)
        if ch == "#"
    }


def part1(trees: set[tuple[int, int]]) -> int:
    # Each grid-aligned square is counted once via its top edge: two trees in
    # the same row, (r, c1) and (r, c2) with c1 < c2, plus the two trees
    # directly below them at distance d = c2 - c1.
    rows: dict[int, list[int]] = {}
    for r, c in sorted(trees):
        rows.setdefault(r, []).append(c)
    count = 0
    for r, cols in rows.items():
        for i, c1 in enumerate(cols):
            for c2 in cols[i + 1:]:
                d = c2 - c1
                if (r + d, c1) in trees and (r + d, c2) in trees:
                    count += 1
    return count


if __name__ == "__main__":
    run(__file__, parse, part1)
