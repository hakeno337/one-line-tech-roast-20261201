#!/usr/bin/env python3
"""One-Line Tech Roast entry.

Writes a single roast line to /output/entry.txt.
Deterministic: the line is a fixed constant, no randomness, no I/O
besides the output file, stdlib only.
"""
import os

LINE = "My phone's autocomplete finished my breakup text with 'per my last email'."

def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
