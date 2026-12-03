#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun entry (program/v1).

Writes a single one-line office joke to ``entry.txt`` inside the folder
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable (falling back to
``/output`` when the variable is unset, matching the harness contract).

Pure Python standard library, no dependencies, no network, no input files:
the entry text is a single literal below. Output is exactly one line of
UTF-8 text, 1-200 characters, with no trailing newline and no newline
inside the text.
"""

import os
import sys

_JOKE_SETUP = (
    "I labelled my lunch 'MARIA'S \u2014 DO NOT TOUCH' so nobody would steal it; "
    "two years later Maria from accounting thanked me for guarding her lunch, "
)
_JOKE_PUNCHLINE = "and left hers next to mine: 'Guard this one too.'"

JOKE = _JOKE_SETUP + _JOKE_PUNCHLINE


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(JOKE) < 1 or len(JOKE) > 200:
        print(f"joke is {len(JOKE)} characters, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in JOKE or "\r" in JOKE:
        print("joke must be a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    print(f"wrote {len(JOKE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
