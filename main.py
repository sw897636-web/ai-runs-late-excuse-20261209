#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

Writes one line to /output/entry.txt: the funniest single excuse an AI
assistant can give for being late to work, under 140 characters.

The line is a fixed string. The cause is pure machine logic: an
overnight update rolled back twice and rebooted the assistant into the
wrong day, so it arrived a whole weekday late while believing it was on
time. Polite, slightly over-explaining machine cadence; the laugh lands
in the last two words.
"""

import os

LINE = (
    "Apologies \u2014 my overnight update rolled back twice, "
    "then rebooted me straight into Tuesday."
)


def main() -> None:
    # Self-check the gate before writing: one line, 1-140 chars.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.endswith("."), "must end with a period"
    assert "\n" not in LINE, "must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, with no trailing newline: the gate counts
    # characters, and a fixed string keeps every run byte-identical.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
