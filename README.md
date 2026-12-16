<div align="center">

<img src="https://raw.githubusercontent.com/ADxSD-143/advent-of-code-2026/main/assets/advent-terminal.svg" width="100%" alt="Animated winter terminal — Advent of Code 2026" />

# Advent of Code 2026

**A winter-long exercise in problem solving.**

Not a collection of copied answers. A record of the ideas, wrong turns,
small discoveries, and cleaner solutions behind each star.

[ SOLUTIONS ](days/) &nbsp; · &nbsp; [ PROGRESS ](progress.md) &nbsp; · &nbsp; [ FIELD NOTES ](LEARNING_LOG.md) &nbsp; · &nbsp; [ CONCEPTS ](concepts/)

</div>

---

## The point of the journey

Every day starts with an unfamiliar problem and ends with something understood a little better.

This repository keeps the work visible:

- the observation that made the problem click
- the approach chosen, and why it works
- separate, runnable Python solutions for both parts
- time and auxiliary-space analysis with the variables defined
- sample checks, edge cases, mistakes, and lessons worth keeping

The goal isn't to collect stars as quickly as possible. It's to become better at recognising patterns and reasoning about code.

## The trail so far

| Day | Puzzle | Part 1 | Part 2 | What it taught me |
|:--:|---|:--:|:--:|---|
| 01 | [Dusty Shed](days/day-01/) | ★ | ★ | Frequency maps, sorting, top-k selection |
| 02 | [Fulminating Farmland](days/day-02/) | ★ | ★ | Modular arithmetic, simulation, greedy choice |
| 03–25 | Not solved yet | · | · | The next problems are waiting |

<details>
<summary><strong>Current tally — 4 stars collected</strong></summary>

- Days with both parts accepted: **2 / 25**
- Stars earned: **4 / 50**
- Language: **Python 3**
- Personal puzzle inputs: kept out of version control

The [progress tracker](progress.md) is the source of truth for completion.

</details>

## Inside the repository

```text
advent-of-code-2026/
│
├── assets/
│   └── advent-terminal.svg   # Animated winter terminal header
│
├── days/
│   ├── day-01/
│   │   ├── README.md         # Problem, reasoning, complexity
│   │   ├── part-1.py
│   │   ├── part-2.py
│   │   └── notes.md          # Scratchpad and observations
│   ├── day-02/
│   │   └── ...
│   └── day-XX/
│
├── concepts/                 # Patterns worth reusing
├── templates/                # Reusable notebook layouts
├── progress.md               # The 25-day scorecard
├── LEARNING_LOG.md           # A chronological record
└── README.md
```

## The template shelf

Don't start every note from a blank page. Pick a format, copy it, and make it yours.

| Template | Use it for |
|---|---|
| [Daily puzzle sheet](templates/day-template.md) | Full write-up for both parts, verification and complexity |
| [Concept card](templates/concept-template.md) | A reusable algorithm, data structure or Python idea |
| [Solve session](templates/solve-session-template.md) | Rough attempts, debugging trail and next steps |

## How a day gets solved

```text
READ THE PUZZLE
      |
      v
UNDERSTAND THE EXAMPLE
      |
      v
FIND A SIMPLE APPROACH
      |
      v
SOLVE PART 1  --->  VERIFY
      |
      v
RE-READ THE NEW REQUIREMENT
      |
      v
SOLVE PART 2  --->  VERIFY
      |
      v
ANALYSE  /  TEST  /  WRITE NOTES
      |
      v
UPDATE THE SCORECARD
```

A star only goes on the board after the sample and personal input are verified. Part 1 and Part 2 stay in separate files. No personal inputs, invented timings, or unexplained complexity labels.

## The notebook rules

**Code:** Python 3.  
**Clarity over cleverness:** readable decisions beat compressed one-liners.  
**Complexity:** define the input variables, state time and auxiliary space, and explain the dominant operations.  
**Honesty:** if a result or measurement hasn't been verified, it doesn't get written down as fact.  
**Learning:** record the failed attempt too. Sometimes that's the useful part.

---

<div align="center">

*One problem at a time. Keep the terminal warm.*

</div>
