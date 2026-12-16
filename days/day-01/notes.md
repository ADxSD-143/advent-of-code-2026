# Day 01 — Working Notes

<badge-placeholder>
## Core idea

The input is a list of container IDs. Repeated IDs matter because their frequencies determine which IDs are selected.

Use `collections.Counter` to build a frequency table.

## Part 1 — Accepted ⭐

- Use `Counter(ids)`.
- `most_common(3)` returns the three IDs with the highest occurrence counts.
- Multiply the ID values with `math.prod`.
- Sample: IDs 76, 57, 43 → product 186276.
- Personal answer: 26547168 (accepted).

## Part 2 — Accepted ⭐

- Reuse the same frequency table.
- Sort `frequencies.items()` by count in ascending order.
- Take the first three IDs and multiply their values.
- Sample: IDs 45, 78, 55 → product 193050.
- Personal input submitted and accepted; numerical answer not recorded.

## Complexity

Let n be the number of input entries and u the number of distinct IDs.

- Part 1: O(n + u) time, O(u) auxiliary space.
- Part 2: O(n + u log u) time, O(u) auxiliary space.

## Important distinction

The frequency determines whether an ID is selected. The final product uses the ID values, not their frequencies.

Personal puzzle input is intentionally not committed.

**Day 01 status: Both parts accepted — 2 stars.**