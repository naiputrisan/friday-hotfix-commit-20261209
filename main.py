#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line to /output/entry.txt (./output/entry.txt as a
local fallback): the git commit subject line for a Friday 5 PM
production hotfix. The line is assembled from fragments so the parts
that make it sharp -- what broke, that it is fixed, and the hour it
happened -- stay visible in the code, then gated to 1-100 chars.
"""

import os
import sys


def build_line() -> str:
    # Conventional-commit prefix: this is a fix, in a real log.
    prefix = "fix"
    # The fix itself: undo the deploy, the fastest honest repair.
    action = "revert"
    # The hour is the story: Friday, 5 PM, the deploy that should
    # never have gone out.
    culprit = "Friday's 5 PM deploy"
    # What broke, stated plainly -- no ticket noise, no explaining.
    damage = "that broke checkout"
    return f"{prefix}: {action} {culprit} {damage}"


def main() -> int:
    line = build_line()

    # The gate: 1-100 characters of UTF-8 text, one line, no fluff.
    # (The scorer counts characters, so the check is on len(line),
    #  while the write itself is UTF-8 encoded.)
    assert 1 <= len(line) <= 100, f"line is {len(line)} chars, must be 1-100"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip() == line, "line must not be only whitespace"
    assert line.encode("utf-8"), "line must be valid UTF-8"

    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print(f"Wrote {len(line)} chars to {path}: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
