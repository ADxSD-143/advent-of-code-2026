"""Advent of Code 2026 — Day 2, Part 2: Fulminating Farmland."""

from pathlib import Path

COLORS = "roygbv"


def get_distance(position: int, target: int) -> int:
    """Return the forward distance to the next waypoint with target index."""
    current = position % len(COLORS)
    distance = (target - current + len(COLORS)) % len(COLORS)

    # The robot must move to the NEXT occurrence, never stay in place.
    return len(COLORS) if distance == 0 else distance


def find_best_color(position: int, counts: dict[str, int]) -> tuple[str, int]:
    """Choose the remaining instruction that gives the greatest movement."""
    best_color = None
    best_distance = 0

    for color in COLORS:
        if counts[color] == 0:
            continue

        target = COLORS.index(color)
        distance = get_distance(position, target)

        if distance > best_distance:
            best_color = color
            best_distance = distance

    # The caller only invokes this while at least one instruction remains.
    return best_color, best_distance


def solve(program: str) -> int:
    """Greedily rearrange instructions and return the resulting total distance."""
    counts = {color: program.count(color) for color in COLORS}

    position = 0
    total = 0
    remaining = len(program)

    while remaining > 0:
        best_color, best_distance = find_best_color(position, counts)

        counts[best_color] -= 1
        remaining -= 1

        position += best_distance
        total += best_distance

    return total


if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    program = input_path.read_text(encoding="utf-8").strip()
    print(f"Part 2: {solve(program)}")
