#!/usr/bin/env python3
"""Funniest 2030 prediction in one line, for make.fun.

Deterministic entrypoint: prints the same single line on every run
and writes that line to the output path (first argument, else
OUTPUT_PATH, else /output/entry.txt, where the grader reads it).
No network, clock, or randomness.
"""

import os
import sys

LINE = (
    "In 2030 my fridge will order oat milk, my car will book its own "
    "service, and I will still be the only one who cannot find my keys."
)


def main(argv):
    if len(LINE) > 160 or "\n" in LINE or "—" in LINE:
        raise SystemExit("entry line fails the bounty gate")
    print(LINE)
    target = argv[1] if len(argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    if target:
        folder = os.path.dirname(os.path.abspath(target))
        os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
