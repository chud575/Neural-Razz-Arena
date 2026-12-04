# Leg Extension Fade — Python twin of pine/leg_extension_fade.pine (python/leg_extension_fade.py)

1h candles (Coinbase). Finished impulse legs of ≥ 5 %; limit entries at 1.25× and 1.5× of the leg, target the leg's start, stop at 2×. P&L per entry in % of price after Bybit VIP 3 fees.


## BTC

### Legs up → shorts (the script's default)

Setups 323; fell to the target with no entry 109; replaced by a newer leg 38; legs skipped while in a trade 189.

| | Trades | Target | Stop | Win rate | Avg per trade | Avg R | Total % | 2016–19 | 2020–22 | 2023–26 | Median hours |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Entry 1 | 176 | 49 | 127 | 28% | -1.17% | -0.23R | -206% | -1.27% (75) | -0.43% (48) | -1.69% (53) | 97 |
| Entry 2 | 157 | 30 | 127 | 19% | -0.56% | -0.20R | -88% | -0.51% (68) | -0.04% (41) | -1.09% (48) | 65 |
| Both | 333 | 79 | 254 | 24% | -0.88% | -0.21R | -294% | -0.91% (143) | -0.25% (89) | -1.40% (101) | 85 |

t-statistic of the per-trade average: -2.0. Deepest drawdown -345% (sum of both entries, in % of price). Last 20 trades: average +1.13%.

### Legs down → longs (mirror image)

Setups 302; fell to the target with no entry 119; replaced by a newer leg 58; legs skipped while in a trade 179.

| | Trades | Target | Stop | Win rate | Avg per trade | Avg R | Total % | 2016–19 | 2020–22 | 2023–26 | Median hours |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Entry 1 | 124 | 51 | 73 | 41% | +1.85% | +0.06R | +230% | +0.95% (54) | +4.03% (34) | +1.14% (36) | 84 |
| Entry 2 | 100 | 27 | 73 | 27% | +2.28% | +0.04R | +228% | +1.54% (45) | +4.52% (27) | +1.31% (28) | 56 |
| Both | 224 | 78 | 146 | 35% | +2.04% | +0.05R | +458% | +1.22% (99) | +4.25% (61) | +1.21% (64) | 75 |

t-statistic of the per-trade average: +2.2. Deepest drawdown -164% (sum of both entries, in % of price). Last 20 trades: average -2.47%.

### Legs up → shorts, stop at 3×

Setups 206; fell to the target with no entry 71; replaced by a newer leg 28; legs skipped while in a trade 306.

| | Trades | Target | Stop | Win rate | Avg per trade | Avg R | Total % | 2016–19 | 2020–22 | 2023–26 | Median hours |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Entry 1 | 107 | 47 | 60 | 44% | -2.13% | -0.11R | -228% | +0.27% (46) | -3.50% (32) | -4.42% (29) | 312 |
| Entry 2 | 97 | 37 | 60 | 38% | -1.36% | -0.07R | -132% | +0.82% (41) | -2.95% (28) | -2.95% (28) | 293 |
| Both | 204 | 84 | 120 | 41% | -1.76% | -0.09R | -360% | +0.53% (87) | -3.24% (60) | -3.70% (57) | 306 |

t-statistic of the per-trade average: -1.5. Deepest drawdown -505% (sum of both entries, in % of price). Last 20 trades: average -0.18%.

## ETH

### Legs up → shorts (the script's default)

Setups 404; fell to the target with no entry 145; replaced by a newer leg 56; legs skipped while in a trade 243.

| | Trades | Target | Stop | Win rate | Avg per trade | Avg R | Total % | 2016–19 | 2020–22 | 2023–26 | Median hours |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Entry 1 | 202 | 65 | 137 | 32% | -0.91% | -0.13R | -184% | -1.50% (71) | -2.35% (68) | +1.31% (63) | 84 |
| Entry 2 | 178 | 41 | 137 | 23% | -0.29% | -0.07R | -52% | +0.00% (64) | -2.79% (58) | +1.96% (56) | 42 |
| Both | 380 | 106 | 274 | 28% | -0.62% | -0.10R | -235% | -0.79% (135) | -2.55% (126) | +1.62% (119) | 65 |

t-statistic of the per-trade average: -1.1. Deepest drawdown -462% (sum of both entries, in % of price). Last 20 trades: average +1.62%.

### Legs down → longs (mirror image)

Setups 425; fell to the target with no entry 165; replaced by a newer leg 82; legs skipped while in a trade 218.

| | Trades | Target | Stop | Win rate | Avg per trade | Avg R | Total % | 2016–19 | 2020–22 | 2023–26 | Median hours |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Entry 1 | 177 | 68 | 109 | 38% | +1.15% | -0.01R | +204% | +0.46% (60) | +3.32% (54) | -0.04% (63) | 75 |
| Entry 2 | 137 | 28 | 109 | 20% | +0.13% | -0.22R | +17% | -0.28% (48) | +1.83% (39) | -0.82% (50) | 42 |
| Both | 314 | 96 | 218 | 31% | +0.71% | -0.10R | +222% | +0.13% (108) | +2.69% (93) | -0.38% (113) | 62 |

t-statistic of the per-trade average: +0.9. Deepest drawdown -284% (sum of both entries, in % of price). Last 20 trades: average -2.16%.

### Legs up → shorts, stop at 3×

Setups 290; fell to the target with no entry 105; replaced by a newer leg 39; legs skipped while in a trade 357.

| | Trades | Target | Stop | Win rate | Avg per trade | Avg R | Total % | 2016–19 | 2020–22 | 2023–26 | Median hours |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Entry 1 | 145 | 68 | 77 | 47% | -3.14% | -0.18R | -455% | -5.56% (50) | -4.96% (47) | +1.17% (48) | 179 |
| Entry 2 | 129 | 52 | 77 | 40% | -2.60% | -0.17R | -336% | -4.29% (45) | -5.76% (40) | +1.98% (44) | 164 |
| Both | 274 | 120 | 154 | 44% | -2.89% | -0.18R | -791% | -4.96% (95) | -5.33% (87) | +1.56% (92) | 169 |

t-statistic of the per-trade average: -2.7. Deepest drawdown -1095% (sum of both entries, in % of price). Last 20 trades: average +4.01%.
