#!/usr/bin/env python3
"""Write one doomsday prediction line to /output/entry.txt.

The prediction is a single fixed line of at most 200 characters: the day
the world ends, with a short funny reason. It names March 14, 2027, the
day the clocks spring forward for daylight saving time, and says the hour
we lose turns out to have been load-bearing, so the world comes down
with it. The day and the reason are one idea: the lost hour is the joke.

The output never changes: every run writes the same bytes. The file is
left world-readable (mode 0644) so the grader can collect it.
"""

import os
import sys

PREDICTION = (
    "March 14, 2027 \u2014 the clocks spring forward, and the hour we lose "
    "turns out to have been load-bearing, so the world comes down with it."
)


def main() -> int:
    line = PREDICTION.strip()
    if not 1 <= len(line) <= 200:
        print(f"prediction is {len(line)} characters, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("prediction must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
