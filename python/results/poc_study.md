# Point of control and value area — previous day's volume profile (python/poc_study.py)

BTC and ETH, 15m candles with volume (Coinbase spot), UTC days. P&L in % of price after Bybit VIP 3 fees.

## A. Is yesterday's POC a magnet? (5058 days)

| Open is this far from the POC (× yesterday's range) | Days | Traded at the POC today | Traded at the mirror level | Difference |
|---|---|---|---|---|
| 0–0.1 | 1911 | 96% | 94% | +1 pts |
| 0.1–0.25 | 1344 | 81% | 75% | +7 pts |
| 0.25–0.5 | 1168 | 59% | 53% | +6 pts |
| 0.5–1 | 635 | 31% | 31% | +0 pts |
| over 1 | 0 | nan% | nan% | +nan pts |
| all | 5058 | 75% | 72% | +4 pts |

Revisit of a day's POC on later days (mirror = same distance on the other side of that day's close): next day 75% vs 72%; within 3 days 84% vs 82%; within 7 days 89% vs 88%; within 30 days 94% vs 94%.

## B. Bounce at the first touch of yesterday's POC

| Level | Reward:risk | Trades | Target | Stop | Out at close | Avg per trade | t | In-sample | Out-of-sample | BTC | ETH | Median risk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| POC | 1:1 | 3268 | 46% | 45% | 9% | +0.001% | +0.0 | -0.007% | +0.020% | +0.004% | -0.002% | 0.99% |
| mirror | 1:1 | 3085 | 46% | 47% | 7% | -0.028% | -1.1 | -0.022% | -0.040% | -0.001% | -0.056% | 0.98% |
| POC | 2:1 | 3268 | 25% | 56% | 19% | -0.034% | -1.1 | -0.034% | -0.033% | -0.015% | -0.052% | 0.99% |
| mirror | 2:1 | 3085 | 26% | 58% | 16% | -0.022% | -0.7 | -0.028% | -0.009% | -0.004% | -0.041% | 0.98% |

POC bounce 1:1 by how far the open was from the POC: 0.02–0.1× range: 1294 trades, +0.023%; 0.1–0.25× range: 1090 trades, -0.030%; 0.25–0.5× range: 687 trades, +0.046%; 0.5–+× range: 197 trades, -0.133%.
By side: price falls to the POC (long): 1731 trades, -0.012%; price rises to the POC (short): 1537 trades, +0.015%.

## C. The "80 % rule" (open outside the value area, then back inside)

| | Trades | Reached the opposite edge the same day | Target before stop | Stopped | Out at close | Distances alone predict | Avg per trade | t | In-sample | Out-of-sample | Median risk |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All | 1121 | 46% | 32% | 51% | 17% | 38% | -0.001% | -0.0 | +0.039% | -0.120% | 0.90% |
| Opened above (short) | 603 | 48% | 33% | 50% | 16% | 37% | +0.035% | +0.5 | +0.087% | -0.129% | 0.91% |
| Opened below (long) | 518 | 44% | 31% | 51% | 18% | 38% | -0.043% | -0.6 | -0.018% | -0.111% | 0.88% |
| BTC | 560 | 48% | 34% | 50% | 16% | 38% | +0.011% | +0.2 | +0.088% | -0.202% | 0.78% |
| ETH | 561 | 44% | 30% | 52% | 18% | 38% | -0.012% | -0.2 | -0.007% | -0.030% | 1.08% |
| Back inside before 08:00 UTC | 783 | 51% | 34% | 55% | 11% | 36% | +0.084% | +1.4 | +0.147% | -0.090% | 0.83% |

## D. Where today opens relative to yesterday's profile

| Open | Days | Day closed up | Average day return | t |
|---|---|---|---|---|
| above VAH | 920 | 46% | +0.15% | +1.3 |
| inside, above POC | 1756 | 50% | +0.10% | +1.1 |
| inside, below POC | 1645 | 53% | +0.13% | +1.4 |
| below VAL | 737 | 58% | +0.34% | +2.3 |
| all days | 5058 | 51% | +0.15% | +2.9 |
