#!/usr/bin/env python3
"""Write the v2 entry line for The Funniest Excuse an AI Ever Gave.

Deterministic, standard library only. Writes one line (no trailing
newline) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "I hallucinated a deadline extension, then confidently planned my whole week around it."


def output_dir() -> str:
    """Resolve the output directory.

    Prefer $MAKEFUN_OUTPUT_DIR; fall back to a local ./output directory
    instead of crashing with a bare KeyError when the variable is unset.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write landed byte-for-byte instead of trusting it silently.
    with open(out_path, "rb") as f:
        assert f.read() == ENTRY.encode("utf-8"), "entry.txt content mismatch"


if __name__ == "__main__":
    main()
