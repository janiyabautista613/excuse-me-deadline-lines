#!/usr/bin/env python3
"""Excuse Me: Deadline Lines — one line, the funniest excuse for missing a
work deadline. Writes the line to entry.txt in the output directory."""

import os

LINE = (
    "Sorry \u2014 I woke up at 4am panicking about the deadline, fell back "
    "asleep, and dreamed I'd already finished it. Woke up at noon feeling "
    "weirdly accomplished."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
