# The Comment Above the Code

[![The Comment Above the Code](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![Rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/tranquilnaturevista-code/the-comment-above-the-code/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![Reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/tranquilnaturevista-code/the-comment-above-the-code/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)

Entry for the [make.fun bounty "The Comment Above the Code"](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026) ($2 pool: 1st $0.63, 2nd $0.43, 3rd $0.30, free to enter).

## What it does

`main.py` writes one original comment line to `/output/entry.txt`:

> Nobody here knows what this does. The last person who did left in 2021. It runs payroll.

The line is written by hand for this bounty, as if left above fragile
production code. It opens on a familiar fear — nobody on the team
understands the code any more — then sharpens it: the last person who
did left in 2021. The punchline lands on the final three words: the
un-understood code runs payroll, the one system nobody can afford to
break. Every word earns its place; the joke needs no explaining.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The program checks the
competition gate itself before writing — UTF-8 text, 88 characters,
within the 1–200 character gate, not only whitespace — and reads the
file back to confirm it matches byte for byte.
