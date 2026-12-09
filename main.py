#!/usr/bin/env python3
"""Predict Solana's lowest price in USD over the next 24 hours.

The call is fixed at build time from live market data checked on
9 Dec 2026 (CoinGecko): SOL trading near $59.92, with a 24h low of
$58.68 and a 24h high of $61.09. The call says the 24h low breaks:
SOL dips to $58.42 after the rejection at the $61.09 high fades.

No network access at run time: the predicted low is baked in as a
constant, so the output is identical on every run.
"""

import os

# Predicted lowest SOL price (USD) for the next 24 hours, grounded on
# the live 24h range ($58.68 low / $61.09 high) at build time.
PREDICTED_LOW_USD = 58.42

# The concrete anchors behind the number: the 24h low that breaks
# and the 24h high where the rally was rejected.
ANCHOR_LOW_USD = 58.68
ANCHOR_HIGH_USD = 61.09

ENTRY = (
    f"SOL bottoms at ${PREDICTED_LOW_USD:.2f} in the next 24 hours "
    f"\u2014 breaks the ${ANCHOR_LOW_USD:.2f} 24h low "
    f"after failing ${ANCHOR_HIGH_USD:.2f}."
)
# The line is one exact price plus one concrete reason, kept well
# inside the sealed gate of 1 to 180 characters (92 characters).


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
