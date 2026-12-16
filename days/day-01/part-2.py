"""Advent of Code 2026 — Day 1, Part 2: Dusty Shed."""

from collections import Counter
from math import prod
from pathlib import Path


def solve(ids: list[int]) -> int:
    """Multiply the three IDs that occur least frequently."""
    frequencies = Counter(ids)
    three_least_common = sorted(
        frequencies.items(),
        key=lambda item: item[1],
    )[:3]
    return prod(container_id for container_id, _ in three_least_common)


if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    ids = [int(value) for value in input_path.read_text(encoding="utf-8").split()]
    print(f"Part 2: {solve(ids)}")
