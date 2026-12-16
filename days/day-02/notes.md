# Day 02 — Working Notes

## Part 1

- Represent the repeating six-colour path with indices 0 through 5.
- Use `position % 6` to recover the robot's current colour.
- Forward distance: `(target - current + 6) % 6`.
- If that distance is zero, use six because the robot must reach the next occurrence.
- Track absolute position separately from total distance, even though both increase by the same amount in this puzzle.

## Part 2

- Store remaining instructions as a frequency dictionary.
- At each move, inspect only colours whose count is positive.
- Reuse the Part 1 distance function to evaluate each available instruction.
- Choose the greatest distance, consume one occurrence, and update the robot state.
- Recompute the choice after every move; a fixed sorted order is not sufficient because the best choice depends on the current position.

## Sample verification

All official examples were checked against the implementations:

- Part 1: 16, 11, 30, 35.
- Part 2: 32, 33, 55, 103.

## Personal result status

- Part 1: 3600 (reported as accepted).
- Part 2: accepted and submitted on Advent of Code; numerical answer not recorded here.

Personal input is deliberately not stored in this repository.
