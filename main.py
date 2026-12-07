#!/usr/bin/env python3
"""GPS joke entry for the make.fun bounty
"The GPS Has No Idea Where You Are"
(u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52).

The program writes exactly one joke line -- a single line spoken by a
GPS unit to a driver who is completely lost -- to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set), then verifies
what it wrote. Python standard library only; the output is fully
deterministic.
"""

import os
import sys

LINE = "In 100 metres, turn left onto Unnamed Road. I named it. I named all of them."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()

    if text != LINE:
        print("self-check FAILED: entry.txt differs from the line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print("self-check FAILED: line is {0} chars, must be 1-200".format(len(text)), file=sys.stderr)
        return 1
    if not text.strip():
        print("self-check FAILED: line is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("self-check FAILED: line must be a single line", file=sys.stderr)
        return 1
    if text != text.rstrip():
        print("self-check FAILED: line has trailing whitespace", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        print("self-check FAILED: line contains control characters", file=sys.stderr)
        return 1

    print("wrote {0} ({1} chars)".format(path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
