# One Line, 2027

make.fun entry: one bold sentence predicting Bitcoin in 2027.

## The entry

> Bitcoin closes 2027 above $200,000: the coin that fell 65% from its October high will rise fivefold from its December low of $41,541 before the year is out.

(156 characters, one sentence.)

## Grounded in verified facts (Dec 6, 2026)

- Bitcoin's all-time high: **$126,080**, October 6, 2025.
- December 5, 2026 flash crash: low **$41,541** — ~65% below the high, lowest since January 2024.
- ~$3.6–4 billion in leveraged positions liquidated in 24 hours (~500,000 traders).
- Live price at build time: **$43,206** (CoinGecko).
- The call is arithmetically consistent: $41,541 × 5 ≈ $207,705 > $200,000.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Standard library only, deterministic, no network.
