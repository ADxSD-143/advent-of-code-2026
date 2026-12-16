# 🎓 Learning Log — Advent of Code 2026

A chronological journal of problem-solving decisions and lessons. The full solution and per-part complexity analysis live in each day's folder.

## Entry template

Copy this section for each solve session:

### 2026-12-11 · Day 01 — Dusty Shed

- **Puzzle link:** [Advent of Code 2026 — Day 1](https://adventofcode.com/2026/day/1)
- **Parts completed:** Part 1 accepted; Part 2 implementation and sample documented, personal submission status not recorded.
- **Key observation:** The task is driven by ID frequencies. Count each distinct ID once in a frequency table, select IDs by occurrence count, then multiply the ID values.
- **Initial approach:** Count the occurrences of every container ID.
- **Final approach:** Use Python's `collections.Counter`; Part 1 selects the three most-common IDs, while Part 2 sorts distinct IDs by frequency in ascending order and selects the first three.
- **Algorithm / data structure:** Hash-map frequency counting, top-k selection, sorting.
- **Time complexity (P1 / P2):** O(n + u) / O(n + u log u), where n is the number of input IDs and u is the number of distinct IDs.
- **Auxiliary space (P1 / P2):** O(u) / O(u), for the frequency table and sorted distinct-ID list.
- **Bug or failed attempt:** The product uses the selected ID values, not their occurrence counts.
- **Most important lesson:** Frequency determines which IDs qualify; the IDs themselves are the values multiplied together.
- **What to revisit:** Confirm and record the personal Part 2 answer and submission if it has been completed.

**Part 1 answer:** 26547168 (reported as accepted).  
**Part 2 answer:** Personal result not recorded.

**Detailed solution:** [Day 01 — Dusty Shed](days/day-01/)

---

### YYYY-MM-DD · Day XX — Puzzle Title

- **Puzzle link:**
- **Parts completed:** Part 1 / Part 2 / Both
- **Key observation:**
- **Initial approach:**
- **Final approach:**
- **Algorithm / data structure:**
- **Time complexity (P1 / P2):**
- **Auxiliary space (P1 / P2):**
- **Bug or failed attempt:**
- **Most important lesson:**
- **What to revisit:**

**Detailed solution:** [Day XX](days/day-XX/)

---

### 2026-12-16 · Day 02 — Fulminating Farmland

- **Puzzle link:** [Advent of Code 2026 — Day 2](https://adventofcode.com/2026/day/2)
- **Parts completed:** Both parts accepted and submitted on Advent of Code.
- **Key observation:** The waypoint sequence repeats every six positions, so the current colour is `position % 6`. A zero modular distance means the next occurrence is six steps away.
- **Initial approach:** Simulate the robot's movement while tracking its absolute position.
- **Final approach:** Part 1 uses a single pass over the fixed instruction sequence. Part 2 maintains colour frequencies and greedily selects the available instruction with the greatest current forward distance.
- **Algorithm / data structure:** Modular arithmetic, simulation, greedy selection, frequency dictionary.
- **Time complexity (P1 / P2):** O(n) / O(n), where n is the number of instructions and the six-colour alphabet is constant.
- **Auxiliary space (P1 / P2):** O(1) / O(1), excluding the input; Part 2 stores exactly six frequency counters.
- **Bug or failed attempt:** The first distance expression needed an explicit zero-distance correction so the robot never stays on its current waypoint.
- **Most important lesson:** A repeating infinite sequence can be represented by a small modular state. In Part 2, the greedy choice must be recalculated after every move because the robot's current position changes.
- **What to revisit:** Preserve the distinction between fixed-order simulation (Part 1) and adaptive greedy selection (Part 2).

**Part 1 answer:** 3600 (reported as accepted).  
**Part 2 answer:** Accepted and submitted; numerical answer not recorded in this log.

**Detailed solution:** [Day 02 — Fulminating Farmland](days/day-02/)

---

