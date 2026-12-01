#!/usr/bin/env python3
"""Write the v2 entry line for The Funniest Excuse an AI Ever Gave.

Deterministic, standard library only. Writes one line (no trailing
newline) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "I hallucinated a deadline extension, then confidently planned my whole week around it."


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
