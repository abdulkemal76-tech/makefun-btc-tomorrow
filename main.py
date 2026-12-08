#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one coherent thesis: direction, the single
key catalyst, and an exact invalidation level) to /output/entry.txt.

Thesis (researched 8 Dec 2026): BTC ~$47,800 after rebounding 19% off
Saturday's $40,800 low. The FOMC decides Wed 9 Dec, 2pm ET; a 25bp hike
is 91-100% priced in, so the decision is a relief event, not a shock.
Target $50,000 (the published bullish trigger); dead on a daily close
below $45,000 (the published bearish trigger). $4.5B of leverage was
flushed in the washout, so the rebound runs on a clean book — no
overhang of stale longs to trip the move on the way up.
"""

import os

ENTRY = (
    "Tomorrow BTC breaks $50,000: the Fed's 25bp hike is 91-100% priced in, "
    "so Wednesday's 2pm ET decision removes the overhang instead of creating "
    "one, and the rebound off Saturday's $40,800 low keeps running with $4.5B "
    "of leverage already flushed. Dead on a daily close below $45,000."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 400, f"entry must be 1-400 chars, got {len(text)}"
    assert text == text.encode("utf-8").decode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
