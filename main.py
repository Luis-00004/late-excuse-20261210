#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line (max 120 characters) to the output path.
Standard library only, deterministic, no trailing newline.
"""

import os
import sys

LINE = "Sorry I'm late: I opened an umbrella indoors, so Grandma made me apologize to the house and restart the morning."


def validate(line):
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line without newline characters")
    if not line.strip():
        raise ValueError("line must not be empty or whitespace-only")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if not 1 <= len(line) <= 120:
        raise ValueError("line must be between 1 and 120 characters")
    return line


def main(argv):
    output_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    line = validate(LINE)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != line:
            raise ValueError("read-back verification failed: output does not match line")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
