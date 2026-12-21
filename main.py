#!/usr/bin/env python3
"""Plead with the alarm: write the one-line snooze excuse to the entry file."""

import os

LINE = (
    "Five more minutes, alarm \u2014 last night at 11:47 I set you like a "
    "responsible adult, and I won't be bossed around by that stranger."
)


def write_entry():
    """Write LINE to /output/entry.txt, falling back to ./entry.txt."""
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            os.chmod(path, 0o644)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the current directory")


if __name__ == "__main__":
    print(write_entry())
