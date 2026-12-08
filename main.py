#!/usr/bin/env python3
"""Solana 24-hour low call for make.fun.

Writes one line to entry.txt: a single predicted lowest SOL price in USD
for the next 24 hours, plus the reason, in the author's own words.

The call is baked in as a constant. The program takes no input and makes
no network calls, so its output is byte-identical on every run.
"""

import os
import sys

# The call, grounded 8 Dec 2026 ~21:22 WIB on live CoinGecko data:
# SOL $59.74, 24h range $58.72-$62.13 (-1.83% on the day),
# 7d range $53.95-$73.65. The $58.72 floor set today breaks as the
# bounce off the $53.95 weekly low stalls below $60.
ENTRY = (
    "SOL's 24-hour low is $57.85 \u2014 today's $58.72 floor breaks "
    "as the bounce off the $53.95 weekly low fades below $60."
)

MAX_CHARS = 180


def main() -> int:
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= MAX_CHARS:
        print(
            f"entry is {len(ENTRY)} chars, outside the 1-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # The harness runs the program in a sandbox with no network; the
    # output directory comes from the environment when provided,
    # otherwise the mounted /output path the task names.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
