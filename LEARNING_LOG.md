# 🎓 Learning Log — Advent of Code 2026

A chronological journal of problem-solving decisions and lessons. The full solution and per-part complexity analysis live in each day's folder.

## Entry template

Copy this section for each solve session:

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
- **Parts completed:** Part 1 answer confirmed; Part 2 implementation completed and official examples checked, personal input result pending.
- **Key observation:** The waypoint sequence repeats every six positions, so the current colour is `position % 6`. A zero modular distance means the next occurrence is six steps away.
- **Initial approach:** Simulate the robot's movement while tracking its absolute position.
- **Final approach:** Part 1 uses a single pass over the fixed instruction sequence. Part 2 maintains colour frequencies and greedily selects the available instruction with the greatest current forward distance.
- **Algorithm / data structure:** Modular arithmetic, simulation, greedy selection, frequency dictionary.
- **Time complexity (P1 / P2):** O(n) / O(n), where n is the number of instructions and the six-colour alphabet is constant.
- **Auxiliary space (P1 / P2):** O(1) / O(1), excluding the input; Part 2 stores exactly six frequency counters.
- **Bug or failed attempt:** The first distance expression needed an explicit zero-distance correction so the robot never stays on its current waypoint.
- **Most important lesson:** A repeating infinite sequence can be represented by a small modular state. In Part 2, the greedy choice must be recalculated after every move because the robot's current position changes.
- **What to revisit:** Run Part 2 against the personal input and submit the resulting answer. Do not record a Part 2 star until accepted.

**Part 1 answer:** 3600 (reported as accepted).  
**Part 2 answer:** Pending personal-input execution and submission.

**Detailed solution:** [Day 02 — Fulminating Farmland](days/day-02/)

---

