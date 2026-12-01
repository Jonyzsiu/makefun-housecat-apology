#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology (make.fun, program/v1).

Writes one original one-line apology from a housecat that knocked a full
cup of coffee onto a keyboard, with no genuine regret anywhere in it.
Deterministic: the same line on every run.
"""

import os

LINE = (
    "I'm sorry your coffee ended up on the keyboard, but it was sitting "
    "in the warmest patch of sun on the desk, and the keys looked "
    "thirstier than you did."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space, and a single sentence.
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert LINE.strip() and "\n" not in LINE, "entry must be one line"
    # Guards: exactly one sentence, ending in a single period, with no
    # other sentence terminators and no apology that takes real blame.
    terminators = [c for c in LINE if c in ".!?"]
    assert terminators == ["."], "entry must be exactly one sentence"
    assert LINE.endswith("."), "entry must end with a period"
    assert "sorry" in LINE.lower(), "entry must frame itself as an apology"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Post-write check: what landed on disk is exactly the intended line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "written entry differs from LINE"
    assert 1 <= len(written) <= 200, "written entry must be 1-200 chars"


if __name__ == "__main__":
    main()
