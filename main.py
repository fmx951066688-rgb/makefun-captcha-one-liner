#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner - make.fun entry.

Writes a single line (at most 200 characters) that a CAPTCHA challenge
says to a human proving they are not a robot, to entry.txt.

Standard library only, no network access.
"""

import os

LINE = "Click every traffic light. I already know you're human \u2014 I just like watching you prove it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
