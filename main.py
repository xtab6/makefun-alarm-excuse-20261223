#!/usr/bin/env python3
"""Write one funny line: the alarm clock's own excuse for not waking you.

The clock is guilty, hit snooze on itself, and is now confessing.
Output: /output/entry.txt, a single English line of at most 160 characters.
"""

import os

LINE = (
    "I didn't fail to ring at 6:00 — I hit snooze on myself, dreamed I was "
    "a church bell on its day off, and woke at 9:47. Your phone is laughing at me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
