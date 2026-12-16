# Day 02 — Fulminating Farmland

- **Date worked on:** 2026-12-16
- **Puzzle:** [Advent of Code 2026 — Day 2](https://adventofcode.com/2026/day/2)
- **Status:** Part 1 answer confirmed; Part 2 implementation sample-verified
- **Stars:** 1 / 2 confirmed
- **Language:** Python 3

## 1. Problem summary

A robot moves along an infinite repeating waypoint sequence:

`roygbvroygbv...`

The six colours map to indices:

| Colour | Index |
|---|---:|
| Red (`r`) | 0 |
| Orange (`o`) | 1 |
| Yellow (`y`) | 2 |
| Green (`g`) | 3 |
| Blue (`b`) | 4 |
| Violet (`v`) | 5 |

The robot starts at position 0 (red). Each instruction tells it to move forward to the next waypoint of that colour. It must always move at least one full step; if it is already on the requested colour, it travels six positions to the next occurrence.

- **Part 1:** Follow the instructions in their original order.
- **Part 2:** Rearrange the instructions dynamically: at every move, choose the remaining colour that produces the greatest forward distance.

## 2. Key observation — the sequence is periodic

The waypoint pattern repeats every six positions. Therefore, the robot's current colour is determined by:

`current = position % 6`

There is no need to construct or store the infinite waypoint sequence. We only track the robot's absolute position.

## 3. Shared movement calculation

Let:
- `position` be the robot's current absolute position.
- `target` be the target colour's index (0 to 5).
- `current = position % 6`.

The forward distance is:

`distance = (target - current + 6) % 6`

If the result is zero, the robot is already on that colour, so the next occurrence is one complete cycle away:

`distance = 6`

This logic is implemented in `get_distance()` in both solution files.

## 4. Part 1 — follow the given order

### Approach

Process the program from left to right. For each instruction, convert its colour to an index, calculate the forward distance, and update both the robot's position and the accumulated distance.

### Algorithm

1. Start with `position = 0` and `total = 0`.
2. For each instruction, look up its target colour index.
3. Calculate the distance using the modular formula.
4. Add the distance to the current position and total.
5. Return the total after all instructions have been processed.

### Implementation

See [part-1.py](part-1.py).

### Complexity analysis

Let `n` be the number of instructions. The colour cycle has a fixed size of six.

| Metric | Complexity | Reason |
|---|---|---|
| Time | O(n) | One pass over the instructions; colour lookup is over a fixed six-character string. |
| Auxiliary space | O(1) | Only a fixed number of variables are maintained. |

### Verification

| Program | Expected | Result |
|---|---:|---:|
| `obbvb` | 16 | 16 |
| `roygbv` | 11 | 11 |
| `vbgyor` | 30 | 30 |
| `vvvvvv` | 35 | 35 |

- [x] Official examples checked
- [x] Personal input answer reported as accepted
- **Part 1 answer:** **3600**

## 5. Part 2 — greedy rearrangement

### What changed?

The instruction order is no longer fixed. At each step, the robot must use whichever remaining instruction produces the largest forward movement from its current position.

This is a greedy selection rule: make the best currently available move, consume exactly one occurrence of that instruction, then repeat from the updated position.

### Approach

Maintain a frequency dictionary containing the number of remaining occurrences of each colour. For each move, inspect the six colours, ignore those with a zero count, calculate their current distances, and select the colour with the greatest distance.

After selecting it:
- Decrease that colour's count by one.
- Advance the robot's position.
- Add the movement to the total.
- Repeat until all instructions have been consumed.

The choice must be recalculated after every move because the robot's position changes.

### Algorithm

1. Count the occurrences of each colour in the original program.
2. Initialise the robot at position 0 and total distance at 0.
3. While instructions remain:
   - Find the available colour with the greatest forward distance.
   - Decrease its frequency by one.
   - Update the position and total distance.
4. Return the accumulated distance.

### Implementation

See [part-2.py](part-2.py).

### Complexity analysis

Let `n` be the number of instructions and let `k = 6` be the fixed number of colours.

| Metric | Complexity | Reason |
|---|---|---|
| Time | O(n) | Counting takes O(6n); each of the n moves scans six colours, so O(6n). Since six is constant, total time is O(n). |
| Auxiliary space | O(1) | The frequency dictionary always stores exactly six entries; only a fixed number of additional variables are used. |

### Verification

| Program | Expected | Result |
|---|---:|---:|
| `rybryb` | 32 | 32 |
| `vrvbvg` | 33 | 33 |
| `groovyyoyo` | 55 | 55 |
| `roygbvroygbvroygbv` | 103 | 103 |

- [x] Official examples checked
- [ ] Personal input answer calculated and submitted
- **Part 2 answer:** Pending — not recorded until the personal input result is verified.

## 6. Part 1 vs Part 2

| Aspect | Part 1 | Part 2 |
|---|---|---|
| Instruction order | Fixed | Chosen dynamically |
| Main technique | Simulation | Greedy selection + frequency counting |
| Time | O(n) | O(n), because the colour set is fixed |
| Auxiliary space | O(1) | O(1) |
| State update | Move to the instructed colour | Select the farthest available colour, consume it, then move |

## 7. Learning notes

- **Concepts:** Modular arithmetic, cyclic sequences, greedy algorithms, frequency maps, simulation, state tracking.
- **Python features:** String iteration, `str.index()`, dictionaries, dictionary comprehensions, `while` loops, tuple returns.
- **Key insight:** The infinite waypoint sequence can be reduced to a six-position cycle using modulo.
- **Part 2 insight:** The best next instruction depends on the robot's current position and the remaining instruction counts. Recompute the best choice after every move.
- **Edge case:** A zero modular distance means six steps, not zero steps.
- **Learning process:** The Part 1 distance function was derived and implemented independently. The Part 2 greedy-selection logic was built with guided practice.

## 8. Running the solutions

Place your personal puzzle input in this folder as `input.txt`. The repository ignores personal input files, so do not force-add it.

Run either file from the repository root:

```bash
python days/day-02/part-1.py
python days/day-02/part-2.py
```

The scripts read `input.txt` from their own folder.

---

*Keep the answer record honest: Part 1 is confirmed as 3600; Part 2 remains pending until the personal input result is available.*
