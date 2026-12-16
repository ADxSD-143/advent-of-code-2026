<div align="center">

<pre>
        .       *          .             *
   *          .       ❄
             ADVENT / 2026
     ─────────────────────────────
        TWENTY-FIVE DAYS IN THE COLD
</pre>

# Advent of Code 2026

**A winter-long exercise in problem solving.**

Not a collection of copied answers. A record of the ideas, wrong turns,
small discoveries, and cleaner solutions behind each star.

<br>

| 01 — 25 | 02 / 25 | 04 / 50 |
|:---:|:---:|:---:|
| **PUZZLES** | **DAYS CLEARED** | **STARS EARNED** |

<br>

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
├── days/
│   ├── day-01/
│   │   ├── README.md       # Problem, reasoning, complexity
│   │   ├── part-1.py
│   │   ├── part-2.py
│   │   └── notes.md        # Scratchpad and observations
│   ├── day-02/
│   │   └── ...
│   └── day-XX/
│
├── concepts/               # Patterns worth reusing
├── templates/              # A starting point for each new day
├── progress.md             # The 25-day scorecard
├── LEARNING_LOG.md         # A chronological record of the journey
└── README.md
```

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

<pre>
       ❄  one problem at a time  ❄

       [  KEEP THE TERMINAL WARM  ]
</pre>

*Built during Advent 2026 — with Python, patience, and a little winter spirit.*

</div>
