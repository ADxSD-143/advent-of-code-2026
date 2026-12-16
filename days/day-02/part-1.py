"""Advent of Code 2026 — Day 2, Part 1: Fulminating Farmland."""

from pathlib import Path

COLORS = "roygbv"


def get_distance(position: int, target: int) -> int:
    """Return the forward distance to the next waypoint with target index."""
    current = position % len(COLORS)
    distance = (target - current + len(COLORS)) % len(COLORS)

    # The robot must move to the NEXT occurrence, never stay in place.
    return len(COLORS) if distance == 0 else distance


def solve(program: str) -> int:
    """Simulate the fixed instruction sequence and return total distance."""
    position = 0
    total = 0

    for instruction in program:
        target = COLORS.index(instruction)
        distance = get_distance(position, target)

        position += distance
        total += distance

    return total


if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    program = input_path.read_text(encoding="utf-8").strip()
    print(f"Part 1: {solve(program)}")
