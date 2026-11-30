#!/usr/bin/env python3
"""One-Line Language Roast: writes a single roast line to /output/entry.txt.

Deterministic: the same line on every run. No network, no randomness.
"""
import os

ROAST = "COBOL still runs your bank because every language that was supposed to replace it retired first."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")

if __name__ == "__main__":
    main()
