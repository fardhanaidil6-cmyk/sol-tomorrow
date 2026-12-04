#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes one price call for Solana (SOL) for tomorrow to /output/entry.txt.
The call is a single decisive number with a dated, checkable thesis and an
invalidation level, per the bounty judge's brief: concrete price, real driver,
checkable invalidation, one or two sentences, 1-300 characters.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $61.50. "
    "After today's 5.9% slide to $64.07 broke the $66 support, momentum plus "
    "thin weekend liquidity keeps sellers in control and the next stop is "
    "$61.50; a daily close back above $66.00 invalidates the call."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 300, f"entry length {len(text)} out of range"
    assert text.count(". ") + 1 <= 2, "entry must be one or two sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
