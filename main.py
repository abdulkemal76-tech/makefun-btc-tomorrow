"""BTC Tomorrow: Sharpest Price Call Wins.

Thesis: after the weekend flush that wiped out more than $4.5B of leveraged
positions, BTC has bounced hard off its low near $40,800 and is trading near
$47,800. The only catalyst that matters in the next 24 hours is Wednesday's
FOMC decision at 2pm ET. A 25bp hike is 91-100% priced in, so the decision
itself is a relief event: it removes the overhang rather than delivering a
shock, and the market's next stop is the $50,000 trigger. The call dies on a
daily close below $45,000, the published bearish trigger.

This program writes the call to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "BTC clears $50,000 in the next 24 hours: Wednesday's 2pm ET FOMC "
    "decision is a 25bp hike the market has already fully priced in, so the "
    "announcement ends the uncertainty instead of landing as a shock. "
    "Invalidated by a daily close below $45,000."
)

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Return the final entry text, validated against the brief's limits."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= 400, f"entry must be 1-400 chars, got {len(text)}"
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(build_entry() + "\n", encoding="utf-8")
    print(f"Wrote {len(build_entry())} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
