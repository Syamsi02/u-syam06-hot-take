#!/usr/bin/env python3
"""Hot Take — one line, 1 to 199 characters: a controversial but true take
on AI coding agents, written to /output/entry.txt."""

import os

ENTRY = "AI coding agents didn't make developers faster; they made skipping code review feel productive."
# Gate: 1-199 characters, one sentence, no hedging. 95 chars.


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
