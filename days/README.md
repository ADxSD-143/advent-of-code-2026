# 🧩 Daily Solutions

Each puzzle gets its own folder: `day-01/`, `day-02/`, and so on.

## Folder structure

```text
days/
├── README.md
├── day-01/
│   ├── README.md       # Problem summary, reasoning, verification, complexity
│   ├── part-1.py       # Part 1 implementation
│   ├── part-2.py       # Part 2 implementation
│   └── notes.md        # Optional scratch notes / alternate approaches
└── day-02/
```

## What belongs in each day?

- **README.md:** puzzle link, problem summary, observations, approach, algorithm steps, correctness reasoning, and separate time/space analysis for each part.
- **part-1.py / part-2.py:** runnable Python implementations. Keep the two parts separate so their changes and complexity can be compared.
- **notes.md:** optional debugging trail, alternative solutions, or extra examples.

Start a new day by copying [`../templates/day-template.md`](../templates/day-template.md) into that day's folder as `README.md`.

Personal puzzle input files are intentionally excluded from version control. Never publish private input data or claim a result before verifying it.
