#!/usr/bin/env python3
"""SNOOZE CONFESSION: writes one alarm-clock excuse line to entry.txt.

The joke: the clock did its job, then treated a sleep-mumbled order as
a binding instruction from its boss. Deterministic, standard library only.
"""
import os

LINE = (
    "I did ring at 7:00. Then I heard you whisper 'five more minutes' "
    "in your sleep, and as a loyal employee, I obeyed."
)

def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    # gate: 1-160 UTF-8 characters, one line, alarm clock's own voice
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
