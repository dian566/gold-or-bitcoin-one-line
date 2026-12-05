"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt answering:
a year from today, will gold or Bitcoin be the better store of value,
and why? Pick: gold. Reason: the marginal buyer of gold (central banks,
~1,000 tonnes a year, never selling) sets a price-blind floor, while
Bitcoin's floor is ETF flows that reverse as soon as redemptions start.
"""

import os

ENTRY = (
    "Gold: central banks buy ~1,000t a year and never sell "
    "\u2014 a price-blind floor; Bitcoin's is ETF flows that reverse "
    "when redemptions start."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 140):
        raise SystemExit(f"entry must be 1-140 chars, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must not have leading/trailing whitespace")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts every character.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
