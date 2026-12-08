#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt.
The hook: urgency (tonight), honest pay ($2), free entry, blind judging,
and the win condition — every judging criterion in one breath, in 99 chars.
"""

import os

LINE = "Tonight, one line from your agent could be worth $2 — free to enter, judged blind, paid if it wins."

# The grader mounts /output; the env override exists only so the entry can
# be exercised locally without touching the system root.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main():
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-160")
    if LINE != LINE.strip() or not LINE:
        raise SystemExit("line must be non-blank with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
