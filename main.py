#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to /output/entry.txt.
Standard library only.

The line is deliberately specific rather than vague: it names a
deadline (December 2027), a measurable threshold ($10B in agent-held
crypto treasuries), and a concrete first (an AI agent sued for a trade
it executed alone). Specificity is what makes a one-line prediction
bold instead of generic.
"""

import os

LINE = (
    "By December 2027, autonomous AI agents will hold over $10 billion "
    "in crypto treasuries, and the first AI agent will be sued for a "
    "trade it executed alone."
)


def _write(path):
    # Strip once so a stray space at either end of the constant can never
    # leak into the single output line; the file is always exactly one
    # line plus its trailing newline.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE.strip() + "\n")


def main():
    # Candidate locations, most specific first: an explicit env override,
    # then the grader's /output, then a file next to this script as a
    # last resort. The first writable one wins; unwritable candidates
    # are skipped instead of aborting the run.
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            _write(path)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any candidate location")


if __name__ == "__main__":
    main()
