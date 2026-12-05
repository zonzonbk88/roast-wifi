#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — writes one roast line to /output/entry.txt."""

import os

ENTRY = "My Wi-Fi shows five full bars and delivers 0.4 Mbps \u2014 the bars are a mood, not a measurement."

def main():
    # Gate self-check: 1-180 chars, single line, non-whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
