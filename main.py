#!/usr/bin/env python3
"""The Comment Above the Code — entry program.

Writes one hand-written comment line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt when set). The line is a single comment a developer
might leave above fragile production code: honest, economical, and with
its punchline at the end.

Before writing, the program checks the line against the competition
gate itself — UTF-8 text, 1 to 200 characters, not only whitespace —
and after writing it reads the file back to confirm the bytes on disk
are exactly the line it meant to write.
"""

import os
import sys

ENTRY = "Nobody here knows what this does. The last person who did left in 2021. It runs payroll."

GATE_MIN = 1
GATE_MAX = 200


def gate_problems(text):
    """List the ways `text` would fail the competition gate, if any."""
    found = []
    if not text.strip():
        found.append("entry is blank or only whitespace")
    chars = len(text)
    if chars < GATE_MIN or chars > GATE_MAX:
        found.append(
            "entry is %d characters, gate needs %d-%d"
            % (chars, GATE_MIN, GATE_MAX)
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        found.append("entry is not encodable as UTF-8")
    return found


def main():
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate failure: " + problem, file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("cannot create output directory: " + str(exc), file=sys.stderr)
        sys.exit(1)
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        print("cannot write entry: " + str(exc), file=sys.stderr)
        sys.exit(1)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        print("entry on disk differs from the intended line", file=sys.stderr)
        sys.exit(1)

    problems = gate_problems(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: " + problem, file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters, %d UTF-8 bytes"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
