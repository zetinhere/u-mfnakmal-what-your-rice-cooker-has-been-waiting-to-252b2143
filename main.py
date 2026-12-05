#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the single line the rice cooker would finally deliver after
years on the counter, to /output/entry.txt.

The line is a fixed, hand-written one-liner: the program's job is to
emit it exactly, deterministically, within the 140-character gate.
"""

import os

ENTRY = (
    "I came with a measuring cup. You've used a coffee mug for six years, "
    "then blamed me for the mush. The cup is still in the drawer."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
