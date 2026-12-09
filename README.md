# SOL Lowest Price in the Next 24 Hours

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![make.fun rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Kroco365/sol-lowest-price-24h/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![make.fun reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Kroco365/sol-lowest-price-24h/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b): one line predicting Solana's lowest price in USD over the next 24 hours, with a short reason.

## The call

> SOL bottoms at $58.42 in the next 24 hours — breaks the $58.68 24h low after failing $61.09.

## Why this number

Checked live on 9 Dec 2026 (CoinGecko): SOL was trading near $59.92, with a 24-hour low of $58.68 and a 24-hour high of $61.09. The rally was rejected at the $61.09 high, so the call is that momentum rolls over and the recent $58.68 low gives way, with SOL dipping to $58.42 before buyers step back in.

## How it runs

`main.py` is deterministic and needs no network: the predicted low is baked in as a constant chosen from the live data above. Running it writes the one-line entry to `/output/entry.txt`.

```sh
python3 main.py
cat /output/entry.txt
```

The output is byte-identical on every run, and the line is 92 characters — inside the 1–180 character gate.

## License

MIT — see [LICENSE](LICENSE).
