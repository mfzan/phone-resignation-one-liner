#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes a single one-line joke, in the phone's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Fully deterministic: the same line every run. No network, no deps.
"""

import os
import sys

os.umask(0o022)

# The entry: the phone as an overworked employee handing in its
# resignation after a 14-hour doomscrolling shift with no lunch break.
ENTRY = "I hereby resign: fourteen hours of doomscrolling, no lunch break, and my overtime is due in battery percentage."

MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Only ever create the directory if needed; never chmod the
    # grader-provided output directory itself (it is root-owned and
    # merely writable -- chmod on it raises PermissionError).
    os.makedirs(out_dir, exist_ok=True)

    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in line):
        print("error: entry contains a control character", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: entry is %d chars, over the %d-char limit"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # The grader collects outputs as another user: the file itself
    # must be world-readable. Only the file is chmodded, never the dir.
    os.chmod(path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
