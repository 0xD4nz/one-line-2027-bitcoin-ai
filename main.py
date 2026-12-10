#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
"""

import os

LINE = (
    "By December 2027, I expect 10,000+ daily Bitcoin transactions from AI "
    "agents anchoring memory hashes at about $2 each \u2014 block space stops "
    "being money's ledger and becomes agents' long-term memory."
)


def main() -> None:
    assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, must be 1-200"
    assert "Bitcoin" in LINE and "AI agent" in LINE, "must name Bitcoin and AI agents"
    assert "2027" in LINE, "must be about 2027"
    # Falsifiable threshold: a daily on-chain count plus a price per anchor.
    assert "10,000+" in LINE and "$2" in LINE and "daily" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")
    print(LINE)


if __name__ == "__main__":
    main()
