#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (at most 120 characters) to
/output/entry.txt. The joke is specific and human: the cat did not
just sit on the keys, she treated being moved as a personal insult,
which is why leaving took so long.
"""

LINE = (
    "Sorry I'm late: my cat sat on my keys, then looked offended "
    "that I needed them more than she needed a throne."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> int:
    import os
    import sys

    text = LINE.strip()
    if not text or "\n" in text:
        print("error: entry must be exactly one non-empty line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: line is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
