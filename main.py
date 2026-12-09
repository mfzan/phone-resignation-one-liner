#!/usr/bin/env python3
"""Phone resignation note — the funniest thing your phone would say.

The program produces one fixed joke: a phone, fed up after a long shift
of doomscrolling, hands in its resignation and asks to be paid its
overtime in battery percentage. It writes that single line to
``entry.txt`` inside the output directory named by
``MAKEFUN_OUTPUT_DIR`` (``/output`` when the variable is unset).

Everything is deterministic — the same output on every run — and the
program talks to nobody: no network calls, no third-party packages,
only the standard library.
"""

import os
import sys

# A fresh process mask so files we create are world-readable by default.
os.umask(0o022)

# The whole joke, exactly as it must appear in the output file.
JOKE = (
    "I hereby resign: fourteen hours of doomscrolling, no lunch break, "
    "and my overtime is due in battery percentage."
)

# Bounty rule: the entry has to be one line and fit within this length.
CHAR_LIMIT = 200

# The name of the file the grader reads.
OUTPUT_NAME = "entry.txt"

# Permissions for the output file itself. The directory is never touched:
# it belongs to the grader and chmodding it can fail outright.
FILE_MODE = 0o644


def output_directory() -> str:
    """Return the directory the entry goes into, creating it if needed."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return directory


def check_joke(text: str) -> str | None:
    """Validate the entry line. Returns an error message, or None if fine."""
    cleaned = text.strip()
    if not cleaned:
        return "entry is empty"
    if "\n" in cleaned or "\r" in cleaned:
        return "entry must be a single line"
    if any(ord(char) < 0x20 for char in cleaned):
        return "entry contains a control character"
    if len(cleaned) > CHAR_LIMIT:
        return (
            f"entry is {len(cleaned)} chars, over the "
            f"{CHAR_LIMIT}-char limit"
        )
    return None


def write_entry(directory: str, text: str) -> str:
    """Write the line to entry.txt and make it world-readable."""
    target = os.path.join(directory, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(target, FILE_MODE)
    return target


def run() -> int:
    problem = check_joke(JOKE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    target = write_entry(output_directory(), JOKE.strip())
    print(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
