# Day 01 — Dusty Shed

- **Puzzle:** [Advent of Code 2026 — Day 1](https://adventofcode.com/2026/day/1)
- **Language:** Python 3
- **Part 1 status:** Accepted
- **Part 2 status:** Personal result not recorded in this repository yet
- **Part 1 answer:** **26547168**

## 1. Problem summary

The input is a list of container ID numbers, with one ID per line. Some IDs appear multiple times.

The task is frequency-based:

- **Part 1:** Find the three IDs that occur most frequently and multiply their ID values.
- **Part 2:** Find the three IDs that occur least frequently and multiply their ID values.

Only the IDs are multiplied; their occurrence counts are used to decide which IDs qualify.

## 2. Key observation

The problem does not require manually counting each ID. Python's `collections.Counter` builds a frequency table:

```python
frequencies = Counter(ids)
```

The resulting mapping stores each distinct ID and its number of occurrences.

## 3. Part 1 — Three most-common IDs

### Approach

1. Read all integer IDs.
2. Build a frequency table with `Counter`.
3. Use `most_common(3)` to obtain the three IDs with the highest frequencies.
4. Multiply those three ID values with `math.prod`.

### Implementation

See [part-1.py](part-1.py).

### Sample verification

Sample input (one ID per line):

```text
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
```

The three most-common IDs are 76, 57, and 43.

```text
76 × 57 × 43 = 186276
```

- [x] Sample result checked: **186276**
- [x] Personal answer reported as accepted
- **Personal answer:** **26547168**

### Complexity analysis

Let:
- **n** = total number of input IDs
- **u** = number of distinct IDs

| Metric | Complexity | Reason |
|---|---|---|
| Time | O(n + u) | Building the Counter takes O(n); selecting the top three with `most_common(3)` is linear in u for a fixed k = 3. |
| Auxiliary space | O(u) | The frequency table stores one entry per distinct ID. |

## 4. Part 2 — Three least-common IDs

### Approach

Part 2 reverses the selection criterion. Reuse the same frequency table, sort its distinct ID/count pairs by occurrence count in ascending order, take the first three, and multiply their ID values.

### Algorithm

1. Count each ID using `Counter`.
2. Sort `frequencies.items()` by the count (ascending).
3. Select the first three entries.
4. Multiply the selected ID values.

### Implementation

See [part-2.py](part-2.py).

### Sample verification

The three least-common IDs in the sample are 45, 78, and 55.

```text
45 × 78 × 55 = 193050
```

- [x] Sample result checked: **193050**
- [ ] Personal input result and submission recorded
- **Personal answer:** Not recorded yet

### Complexity analysis

Let:
- **n** = total number of input IDs
- **u** = number of distinct IDs

| Metric | Complexity | Reason |
|---|---|---|
| Time | O(n + u log u) | Counting takes O(n), and sorting the u distinct IDs takes O(u log u). |
| Auxiliary space | O(u) | The Counter and sorted list store up to u distinct ID/count pairs. |

## 5. Part 1 vs Part 2

| Aspect | Part 1 | Part 2 |
|---|---|---|
| Selection | Three highest frequencies | Three lowest frequencies |
| Main tool | `Counter.most_common(3)` | Sort frequency pairs ascending |
| Time | O(n + u) | O(n + u log u) |
| Auxiliary space | O(u) | O(u) |

## 6. Learning notes

- **Concepts:** Frequency counting, hash maps, sorting, top-k selection.
- **Python features:** `collections.Counter`, `Counter.most_common()`, `sorted()`, `math.prod()`, list comprehensions, `pathlib.Path`.
- **Key insight:** Count first, select IDs by their frequencies, then multiply the ID values—not the frequencies.
- **Part 2 insight:** The same frequency table supports the opposite query by sorting counts in ascending order.
- **What to revisit:** Record the personal Part 2 answer once its input run and Advent of Code submission are confirmed.

## 7. Running the solutions

Place your personal puzzle input in this folder as `input.txt`, one ID per line. Personal input files are excluded from version control.

Run from the repository root:

```bash
python days/day-01/part-1.py
python days/day-01/part-2.py
```

---

*Part 1 is recorded as accepted. Part 2's sample is verified; its personal result is intentionally left blank until confirmed.*
