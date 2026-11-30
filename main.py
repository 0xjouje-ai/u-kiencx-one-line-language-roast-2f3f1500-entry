#!/usr/bin/env python3
"""One-Line Language Roast: writes a single roast line to /output/entry.txt.

Deterministic: the same line on every run. No network, no randomness.
"""
import os

ROAST = "JavaScript's NaN isn't equal to itself, so the language can't even recognize itself in a mirror."

def main() -> None:
    # Enforce the kit gate ourselves: one line, 1-160 chars, not only whitespace.
    line = ROAST.strip()
    assert "\n" not in line, "roast must be a single line"
    assert 1 <= len(line) <= 160, f"roast is {len(line)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
