#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes the single line a CAPTCHA challenge says to the human proving
they are not a robot, to /output/entry.txt.

The line is the machine's own voice: polite, suspicious, faintly smug.
The checkbox — the one object every human has clicked a thousand times —
gets nervous and moves, and the CAPTCHA covers for both of them with
fake politeness.
"""

import os

LINE = (
    "The checkbox moved. It does that when it's nervous. "
    "Click it again, gently, like you mean it, and we can both "
    "go back to pretending you're human."
)


def main() -> None:
    # Zero-defect pre-check: the sealed gate refuses anything outside
    # 1-200 characters, anything only whitespace, or a second line.
    # Fail loudly here instead of shipping an entry the judge never sees.
    if not 1 <= len(LINE) <= 200 or not LINE.strip() or "\n" in LINE:
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
