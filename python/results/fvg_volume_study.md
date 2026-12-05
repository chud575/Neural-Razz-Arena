# Fair value gap after a high-volume impulse candle (python/fvg_volume_study.py)

Limit entry at the near edge of the gap when price returns to it (within 48 candles), stop at the far edge. R after Bybit VIP 3 fees. 'Predicted' = the win rate the stop and target distances alone give.


## BTC 1h — Shorts (bearish gaps): 4360 gaps, 88% revisited within 48 candles (2016-01-10 → 2026-12-03)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 3946 | 31% | 33% | 0.45% | -0.20R | -9.0 | -0.20R | -0.23R (1102.0) |
| Impulse volume ≥ 150 | 1961 | 32% | 33% | 0.65% | -0.13R | -4.0 | -0.11R | -0.18R (536.0) |
| Impulse volume ≥ 250 | 1030 | 32% | 33% | 0.83% | -0.11R | -2.5 | -0.08R | -0.18R (316.0) |
| Impulse volume < 150 | 1985 | 29% | 33% | 0.33% | -0.28R | -8.8 | -0.28R | -0.27R (566.0) |
| Impulse body ≥ 2 ATR | 801 | 34% | 33% | 1.04% | -0.02R | -0.3 | +0.02R | -0.13R (208.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 733 | 34% | 33% | 1.08% | -0.03R | -0.6 | +0.01R | -0.13R (195.0) |
| With the daily trend | 1745 | 32% | 33% | 0.49% | -0.16R | -4.7 | -0.13R | -0.24R (502.0) |
| Against the daily trend | 2157 | 29% | 33% | 0.41% | -0.24R | -8.0 | -0.25R | -0.22R (600.0) |
| Volume ≥ 150, with the daily trend | 923 | 32% | 33% | 0.71% | -0.11R | -2.3 | -0.09R | -0.16R (262.0) |
| Volume ≥ 150, against the daily trend | 1019 | 31% | 33% | 0.58% | -0.15R | -3.4 | -0.13R | -0.21R (274.0) |
| Volume ≥ 150, right side of the EMA 200 | 1332 | 32% | 33% | 0.71% | -0.13R | -3.3 | -0.07R | -0.26R (392.0) |
| Volume ≥ 150, revisited within 6 candles | 1524 | 31% | 33% | 0.63% | -0.15R | -4.0 | -0.12R | -0.23R (386.0) |
| Volume ≥ 150, revisited after 6+ candles | 437 | 33% | 33% | 0.70% | -0.08R | -1.1 | -0.08R | -0.07R (150.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 1961 | 44% | 50% | 0.65% | -0.20R | -8.7 | -0.18R | -0.27R (536.0) |
| far edge of the box / 2R | 1961 | 32% | 33% | 0.65% | -0.13R | -4.0 | -0.11R | -0.18R (536.0) |
| far edge of the box / 3R | 1960 | 25% | 25% | 0.65% | -0.10R | -2.6 | -0.08R | -0.16R (535.0) |
| far edge of the box / the low before the pullback | 1892 | 33% | 33% | 0.62% | -0.07R | -1.6 | -0.02R | -0.19R (527.0) |
| impulse candle extreme / 1R | 1961 | 48% | 50% | 1.57% | -0.05R | -2.4 | -0.04R | -0.08R (536.0) |
| impulse candle extreme / 2R | 1959 | 35% | 33% | 1.57% | +0.03R | +1.0 | +0.04R | +0.02R (534.0) |
| impulse candle extreme / 3R | 1959 | 26% | 25% | 1.57% | +0.04R | +0.9 | +0.05R | +0.00R (534.0) |
| impulse candle extreme / the low before the pullback | 1565 | 47% | 48% | 1.48% | -0.02R | -0.5 | +0.01R | -0.09R (436.0) |

## BTC 1h — Longs (bullish gaps): 4875 gaps, 86% revisited within 48 candles (2016-01-10 → 2026-12-02)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 4396 | 29% | 33% | 0.42% | -0.27R | -12.6 | -0.30R | -0.17R (1164.0) |
| Impulse volume ≥ 150 | 1851 | 32% | 33% | 0.62% | -0.15R | -4.5 | -0.16R | -0.13R (563.0) |
| Impulse volume ≥ 250 | 878 | 34% | 33% | 0.80% | -0.07R | -1.4 | -0.05R | -0.10R (311.0) |
| Impulse volume < 150 | 2545 | 28% | 33% | 0.33% | -0.35R | -12.8 | -0.40R | -0.21R (601.0) |
| Impulse body ≥ 2 ATR | 776 | 34% | 33% | 1.06% | -0.06R | -1.2 | -0.13R | +0.11R (219.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 684 | 34% | 33% | 1.12% | -0.04R | -0.8 | -0.10R | +0.10R (199.0) |
| With the daily trend | 2633 | 30% | 33% | 0.41% | -0.25R | -9.2 | -0.29R | -0.14R (674.0) |
| Against the daily trend | 1701 | 29% | 33% | 0.47% | -0.28R | -8.4 | -0.32R | -0.20R (490.0) |
| Volume ≥ 150, with the daily trend | 1075 | 33% | 33% | 0.59% | -0.12R | -2.7 | -0.12R | -0.11R (337.0) |
| Volume ≥ 150, against the daily trend | 758 | 30% | 33% | 0.67% | -0.20R | -3.8 | -0.21R | -0.15R (226.0) |
| Volume ≥ 150, right side of the EMA 200 | 1434 | 33% | 33% | 0.61% | -0.11R | -2.9 | -0.12R | -0.10R (437.0) |
| Volume ≥ 150, revisited within 6 candles | 1416 | 31% | 33% | 0.60% | -0.17R | -4.6 | -0.19R | -0.13R (426.0) |
| Volume ≥ 150, revisited after 6+ candles | 435 | 34% | 33% | 0.71% | -0.08R | -1.1 | -0.06R | -0.10R (137.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 1851 | 45% | 50% | 0.62% | -0.21R | -8.6 | -0.20R | -0.23R (563.0) |
| far edge of the box / 2R | 1851 | 32% | 33% | 0.62% | -0.15R | -4.5 | -0.16R | -0.13R (563.0) |
| far edge of the box / 3R | 1851 | 25% | 25% | 0.62% | -0.13R | -3.1 | -0.15R | -0.07R (563.0) |
| far edge of the box / the low before the pullback | 1731 | 34% | 35% | 0.59% | -0.07R | -1.4 | -0.06R | -0.07R (541.0) |
| impulse candle extreme / 1R | 1851 | 51% | 50% | 1.50% | -0.03R | -1.4 | -0.04R | -0.00R (563.0) |
| impulse candle extreme / 2R | 1851 | 35% | 33% | 1.50% | +0.00R | +0.1 | -0.04R | +0.10R (563.0) |
| impulse candle extreme / 3R | 1851 | 29% | 25% | 1.50% | +0.08R | +2.0 | +0.05R | +0.17R (563.0) |
| impulse candle extreme / the low before the pullback | 1330 | 49% | 48% | 1.35% | +0.01R | +0.4 | +0.03R | -0.03R (420.0) |

## ETH 1h — Shorts (bearish gaps): 4342 gaps, 88% revisited within 48 candles (2016-06-10 → 2026-12-04)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 3896 | 31% | 33% | 0.63% | -0.15R | -6.6 | -0.16R | -0.12R (1105.0) |
| Impulse volume ≥ 150 | 1926 | 33% | 33% | 0.84% | -0.09R | -2.6 | -0.09R | -0.07R (563.0) |
| Impulse volume ≥ 250 | 1015 | 34% | 33% | 1.01% | -0.03R | -0.7 | -0.05R | +0.01R (311.0) |
| Impulse volume < 150 | 1970 | 30% | 33% | 0.50% | -0.21R | -6.7 | -0.23R | -0.17R (542.0) |
| Impulse body ≥ 2 ATR | 701 | 36% | 33% | 1.41% | +0.04R | +0.8 | +0.06R | +0.01R (209.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 639 | 37% | 33% | 1.45% | +0.08R | +1.4 | +0.11R | +0.01R (195.0) |
| With the daily trend | 2012 | 31% | 33% | 0.63% | -0.17R | -5.4 | -0.18R | -0.14R (598.0) |
| Against the daily trend | 1842 | 32% | 33% | 0.63% | -0.13R | -3.8 | -0.13R | -0.11R (507.0) |
| Volume ≥ 150, with the daily trend | 990 | 32% | 33% | 0.89% | -0.11R | -2.4 | -0.11R | -0.10R (317.0) |
| Volume ≥ 150, against the daily trend | 921 | 33% | 33% | 0.81% | -0.07R | -1.4 | -0.07R | -0.04R (246.0) |
| Volume ≥ 150, right side of the EMA 200 | 1358 | 32% | 33% | 0.91% | -0.09R | -2.4 | -0.09R | -0.09R (421.0) |
| Volume ≥ 150, revisited within 6 candles | 1525 | 32% | 33% | 0.82% | -0.10R | -2.7 | -0.09R | -0.12R (432.0) |
| Volume ≥ 150, revisited after 6+ candles | 401 | 34% | 33% | 0.92% | -0.03R | -0.4 | -0.08R | +0.08R (131.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 1926 | 45% | 50% | 0.84% | -0.15R | -6.7 | -0.15R | -0.17R (563.0) |
| far edge of the box / 2R | 1926 | 33% | 33% | 0.84% | -0.09R | -2.6 | -0.09R | -0.07R (563.0) |
| far edge of the box / 3R | 1926 | 25% | 25% | 0.84% | -0.06R | -1.5 | -0.05R | -0.10R (563.0) |
| far edge of the box / the low before the pullback | 1869 | 33% | 33% | 0.82% | -0.02R | -0.6 | -0.04R | +0.02R (547.0) |
| impulse candle extreme / 1R | 1926 | 50% | 50% | 1.98% | -0.02R | -1.0 | -0.03R | -0.01R (563.0) |
| impulse candle extreme / 2R | 1925 | 33% | 33% | 1.98% | -0.02R | -0.5 | -0.01R | -0.03R (562.0) |
| impulse candle extreme / 3R | 1925 | 26% | 25% | 1.98% | +0.03R | +0.7 | +0.04R | +0.01R (562.0) |
| impulse candle extreme / the low before the pullback | 1547 | 48% | 48% | 1.90% | +0.02R | +0.6 | +0.01R | +0.04R (447.0) |

## ETH 1h — Longs (bullish gaps): 4615 gaps, 87% revisited within 48 candles (2016-06-11 → 2026-12-04)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 4175 | 31% | 33% | 0.61% | -0.18R | -8.1 | -0.16R | -0.22R (1137.0) |
| Impulse volume ≥ 150 | 1888 | 33% | 33% | 0.82% | -0.08R | -2.4 | -0.05R | -0.14R (565.0) |
| Impulse volume ≥ 250 | 940 | 35% | 33% | 0.99% | -0.03R | -0.6 | +0.05R | -0.20R (303.0) |
| Impulse volume < 150 | 2287 | 28% | 33% | 0.50% | -0.26R | -8.9 | -0.24R | -0.30R (572.0) |
| Impulse body ≥ 2 ATR | 662 | 36% | 33% | 1.50% | +0.03R | +0.4 | +0.04R | -0.02R (200.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 588 | 36% | 33% | 1.53% | +0.03R | +0.5 | +0.06R | -0.05R (176.0) |
| With the daily trend | 2162 | 32% | 33% | 0.61% | -0.13R | -4.2 | -0.10R | -0.19R (574.0) |
| Against the daily trend | 1954 | 29% | 33% | 0.59% | -0.24R | -7.5 | -0.23R | -0.24R (563.0) |
| Volume ≥ 150, with the daily trend | 988 | 36% | 33% | 0.79% | +0.00R | +0.0 | +0.04R | -0.08R (286.0) |
| Volume ≥ 150, against the daily trend | 877 | 30% | 33% | 0.85% | -0.18R | -3.9 | -0.18R | -0.19R (279.0) |
| Volume ≥ 150, right side of the EMA 200 | 1388 | 34% | 33% | 0.84% | -0.06R | -1.5 | -0.02R | -0.15R (405.0) |
| Volume ≥ 150, revisited within 6 candles | 1455 | 34% | 33% | 0.82% | -0.06R | -1.7 | -0.05R | -0.09R (408.0) |
| Volume ≥ 150, revisited after 6+ candles | 433 | 32% | 33% | 0.82% | -0.13R | -1.9 | -0.06R | -0.24R (157.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 1888 | 46% | 50% | 0.82% | -0.15R | -6.5 | -0.14R | -0.19R (565.0) |
| far edge of the box / 2R | 1888 | 33% | 33% | 0.82% | -0.08R | -2.4 | -0.05R | -0.14R (565.0) |
| far edge of the box / 3R | 1887 | 26% | 25% | 0.82% | -0.04R | -1.1 | -0.02R | -0.11R (564.0) |
| far edge of the box / the low before the pullback | 1808 | 35% | 34% | 0.80% | -0.06R | -1.4 | -0.02R | -0.14R (544.0) |
| impulse candle extreme / 1R | 1886 | 51% | 50% | 1.96% | -0.00R | -0.1 | -0.01R | +0.03R (563.0) |
| impulse candle extreme / 2R | 1886 | 36% | 33% | 1.96% | +0.04R | +1.2 | +0.05R | +0.01R (563.0) |
| impulse candle extreme / 3R | 1886 | 28% | 25% | 1.96% | +0.09R | +2.3 | +0.13R | +0.02R (563.0) |
| impulse candle extreme / the low before the pullback | 1455 | 49% | 49% | 1.81% | -0.03R | -1.1 | -0.02R | -0.05R (428.0) |

## BTC 15m — Shorts (bearish gaps): 11049 gaps, 88% revisited within 48 candles (2020-01-03 → 2026-12-04)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 9946 | 32% | 33% | 0.18% | -0.36R | -24.1 | -0.35R | -0.40R (3344.0) |
| Impulse volume ≥ 150 | 4135 | 32% | 33% | 0.26% | -0.25R | -11.1 | -0.27R | -0.21R (1282.0) |
| Impulse volume ≥ 250 | 2174 | 31% | 33% | 0.31% | -0.24R | -7.6 | -0.27R | -0.16R (658.0) |
| Impulse volume < 150 | 5811 | 31% | 33% | 0.14% | -0.44R | -22.1 | -0.40R | -0.51R (2062.0) |
| Impulse body ≥ 2 ATR | 1409 | 30% | 33% | 0.46% | -0.23R | -6.2 | -0.26R | -0.16R (414.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 1251 | 31% | 33% | 0.49% | -0.20R | -4.9 | -0.24R | -0.08R (349.0) |
| With the daily trend | 4616 | 32% | 33% | 0.19% | -0.35R | -15.5 | -0.35R | -0.34R (1662.0) |
| Against the daily trend | 5118 | 31% | 33% | 0.17% | -0.38R | -18.3 | -0.35R | -0.45R (1682.0) |
| Volume ≥ 150, with the daily trend | 1950 | 33% | 33% | 0.28% | -0.23R | -6.9 | -0.25R | -0.20R (676.0) |
| Volume ≥ 150, against the daily trend | 2098 | 32% | 33% | 0.25% | -0.27R | -8.5 | -0.29R | -0.23R (606.0) |
| Volume ≥ 150, right side of the EMA 200 | 2921 | 33% | 33% | 0.28% | -0.22R | -8.2 | -0.25R | -0.17R (951.0) |
| Volume ≥ 150, revisited within 6 candles | 3383 | 32% | 33% | 0.26% | -0.26R | -10.3 | -0.28R | -0.22R (1055.0) |
| Volume ≥ 150, revisited after 6+ candles | 752 | 33% | 33% | 0.28% | -0.23R | -4.3 | -0.26R | -0.17R (227.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 4136 | 44% | 50% | 0.26% | -0.34R | -19.9 | -0.33R | -0.34R (1283.0) |
| far edge of the box / 2R | 4135 | 32% | 33% | 0.26% | -0.25R | -11.1 | -0.27R | -0.21R (1282.0) |
| far edge of the box / 3R | 4135 | 25% | 25% | 0.26% | -0.22R | -7.7 | -0.25R | -0.14R (1282.0) |
| far edge of the box / the low before the pullback | 4080 | 31% | 31% | 0.26% | -0.23R | -7.7 | -0.25R | -0.18R (1266.0) |
| impulse candle extreme / 1R | 4135 | 50% | 50% | 0.69% | -0.06R | -4.1 | -0.07R | -0.05R (1282.0) |
| impulse candle extreme / 2R | 4135 | 34% | 33% | 0.69% | -0.05R | -2.1 | -0.06R | -0.03R (1282.0) |
| impulse candle extreme / 3R | 4132 | 25% | 25% | 0.69% | -0.08R | -3.0 | -0.11R | -0.02R (1281.0) |
| impulse candle extreme / the low before the pullback | 3519 | 47% | 48% | 0.65% | -0.09R | -4.4 | -0.10R | -0.06R (1091.0) |

## BTC 15m — Longs (bullish gaps): 11953 gaps, 88% revisited within 48 candles (2020-01-03 → 2026-12-04)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 10832 | 32% | 33% | 0.17% | -0.37R | -25.8 | -0.34R | -0.45R (3508.0) |
| Impulse volume ≥ 150 | 4289 | 31% | 33% | 0.25% | -0.31R | -14.1 | -0.30R | -0.34R (1333.0) |
| Impulse volume ≥ 250 | 2151 | 31% | 33% | 0.29% | -0.26R | -8.3 | -0.25R | -0.29R (671.0) |
| Impulse volume < 150 | 6543 | 32% | 33% | 0.14% | -0.41R | -21.8 | -0.36R | -0.51R (2175.0) |
| Impulse body ≥ 2 ATR | 1461 | 34% | 33% | 0.43% | -0.14R | -3.6 | -0.11R | -0.20R (468.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 1262 | 34% | 33% | 0.45% | -0.12R | -2.9 | -0.09R | -0.19R (398.0) |
| With the daily trend | 5916 | 32% | 33% | 0.17% | -0.35R | -17.9 | -0.31R | -0.43R (1890.0) |
| Against the daily trend | 4680 | 31% | 33% | 0.18% | -0.40R | -18.2 | -0.36R | -0.47R (1618.0) |
| Volume ≥ 150, with the daily trend | 2321 | 32% | 33% | 0.23% | -0.29R | -9.6 | -0.29R | -0.31R (721.0) |
| Volume ≥ 150, against the daily trend | 1877 | 30% | 33% | 0.26% | -0.34R | -10.1 | -0.32R | -0.38R (612.0) |
| Volume ≥ 150, right side of the EMA 200 | 3303 | 31% | 33% | 0.25% | -0.31R | -12.4 | -0.30R | -0.35R (1012.0) |
| Volume ≥ 150, revisited within 6 candles | 3424 | 31% | 33% | 0.24% | -0.32R | -12.8 | -0.31R | -0.34R (1080.0) |
| Volume ≥ 150, revisited after 6+ candles | 865 | 31% | 33% | 0.27% | -0.29R | -5.8 | -0.27R | -0.35R (253.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 4289 | 41% | 50% | 0.25% | -0.40R | -24.2 | -0.40R | -0.40R (1333.0) |
| far edge of the box / 2R | 4289 | 31% | 33% | 0.25% | -0.31R | -14.1 | -0.30R | -0.34R (1333.0) |
| far edge of the box / 3R | 4289 | 25% | 25% | 0.25% | -0.26R | -9.6 | -0.25R | -0.30R (1333.0) |
| far edge of the box / the low before the pullback | 4224 | 31% | 32% | 0.24% | -0.30R | -10.7 | -0.29R | -0.31R (1322.0) |
| impulse candle extreme / 1R | 4289 | 49% | 50% | 0.66% | -0.11R | -7.0 | -0.11R | -0.11R (1333.0) |
| impulse candle extreme / 2R | 4289 | 33% | 33% | 0.66% | -0.10R | -4.4 | -0.10R | -0.10R (1333.0) |
| impulse candle extreme / 3R | 4288 | 25% | 25% | 0.66% | -0.09R | -3.2 | -0.06R | -0.15R (1333.0) |
| impulse candle extreme / the low before the pullback | 3454 | 48% | 49% | 0.61% | -0.12R | -6.3 | -0.12R | -0.12R (1080.0) |

## BTC 4h — Shorts (bearish gaps): 1091 gaps, 86% revisited within 48 candles (2016-02-07 → 2026-12-03)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 958 | 31% | 33% | 1.02% | -0.09R | -2.1 | -0.09R | -0.11R (300.0) |
| Impulse volume ≥ 150 | 514 | 30% | 33% | 1.34% | -0.12R | -2.0 | -0.13R | -0.11R (163.0) |
| Impulse volume ≥ 250 | 220 | 33% | 33% | 1.69% | -0.03R | -0.3 | +0.01R | -0.09R (81.0) |
| Impulse volume < 150 | 444 | 33% | 33% | 0.82% | -0.06R | -0.9 | -0.03R | -0.12R (137.0) |
| Impulse body ≥ 2 ATR | 184 | 31% | 33% | 2.21% | -0.07R | -0.6 | -0.14R | +0.08R (64.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 168 | 30% | 33% | 2.34% | -0.10R | -1.0 | -0.17R | +0.03R (58.0) |
| With the daily trend | 479 | 33% | 33% | 1.17% | -0.03R | -0.5 | -0.02R | -0.05R (153.0) |
| Against the daily trend | 476 | 30% | 33% | 0.92% | -0.15R | -2.4 | -0.14R | -0.17R (147.0) |
| Volume ≥ 150, with the daily trend | 264 | 31% | 33% | 1.46% | -0.09R | -1.1 | -0.09R | -0.10R (94.0) |
| Volume ≥ 150, against the daily trend | 248 | 29% | 33% | 1.25% | -0.15R | -1.7 | -0.17R | -0.11R (69.0) |
| Volume ≥ 150, right side of the EMA 200 | 338 | 32% | 33% | 1.34% | -0.06R | -0.8 | -0.05R | -0.10R (116.0) |
| Volume ≥ 150, revisited within 6 candles | 410 | 30% | 33% | 1.30% | -0.12R | -1.7 | -0.12R | -0.10R (136.0) |
| Volume ≥ 150, revisited after 6+ candles | 104 | 29% | 33% | 1.46% | -0.16R | -1.2 | -0.16R | -0.14R (27.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 514 | 44% | 50% | 1.34% | -0.15R | -3.3 | -0.16R | -0.11R (163.0) |
| far edge of the box / 2R | 514 | 30% | 33% | 1.34% | -0.12R | -2.0 | -0.13R | -0.11R (163.0) |
| far edge of the box / 3R | 514 | 22% | 25% | 1.34% | -0.15R | -2.0 | -0.18R | -0.06R (163.0) |
| far edge of the box / the low before the pullback | 484 | 32% | 35% | 1.28% | -0.08R | -1.0 | -0.08R | -0.08R (161.0) |
| impulse candle extreme / 1R | 514 | 47% | 50% | 3.00% | -0.05R | -1.1 | -0.02R | -0.11R (163.0) |
| impulse candle extreme / 2R | 513 | 30% | 33% | 2.98% | -0.08R | -1.2 | -0.06R | -0.11R (162.0) |
| impulse candle extreme / 3R | 513 | 23% | 25% | 2.98% | -0.05R | -0.6 | -0.03R | -0.08R (162.0) |
| impulse candle extreme / the low before the pullback | 376 | 44% | 49% | 2.90% | -0.07R | -1.1 | -0.03R | -0.15R (126.0) |

## BTC 4h — Longs (bullish gaps): 1328 gaps, 84% revisited within 48 candles (2016-02-13 → 2026-12-01)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 1156 | 33% | 33% | 0.98% | -0.09R | -2.2 | -0.11R | -0.05R (311.0) |
| Impulse volume ≥ 150 | 525 | 33% | 33% | 1.29% | -0.06R | -1.0 | -0.04R | -0.12R (152.0) |
| Impulse volume ≥ 250 | 215 | 33% | 33% | 1.63% | -0.07R | -0.7 | +0.04R | -0.25R (81.0) |
| Impulse volume < 150 | 631 | 32% | 33% | 0.76% | -0.12R | -2.1 | -0.16R | +0.02R (159.0) |
| Impulse body ≥ 2 ATR | 223 | 33% | 33% | 2.04% | -0.06R | -0.6 | -0.05R | -0.07R (64.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 194 | 34% | 33% | 2.09% | -0.05R | -0.5 | -0.02R | -0.12R (55.0) |
| With the daily trend | 703 | 34% | 33% | 0.95% | -0.07R | -1.2 | -0.12R | +0.08R (188.0) |
| Against the daily trend | 448 | 31% | 33% | 1.06% | -0.14R | -2.2 | -0.11R | -0.24R (123.0) |
| Volume ≥ 150, with the daily trend | 328 | 35% | 33% | 1.24% | -0.02R | -0.2 | -0.01R | -0.04R (96.0) |
| Volume ≥ 150, against the daily trend | 196 | 31% | 33% | 1.55% | -0.14R | -1.4 | -0.09R | -0.25R (56.0) |
| Volume ≥ 150, right side of the EMA 200 | 402 | 34% | 33% | 1.24% | -0.05R | -0.7 | -0.03R | -0.11R (119.0) |
| Volume ≥ 150, revisited within 6 candles | 428 | 34% | 33% | 1.28% | -0.04R | -0.6 | -0.02R | -0.10R (124.0) |
| Volume ≥ 150, revisited after 6+ candles | 97 | 30% | 33% | 1.43% | -0.16R | -1.2 | -0.15R | -0.20R (28.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 525 | 47% | 50% | 1.29% | -0.12R | -2.6 | -0.09R | -0.19R (152.0) |
| far edge of the box / 2R | 525 | 33% | 33% | 1.29% | -0.06R | -1.0 | -0.04R | -0.12R (152.0) |
| far edge of the box / 3R | 525 | 28% | 25% | 1.29% | +0.05R | +0.6 | +0.06R | +0.01R (152.0) |
| far edge of the box / the low before the pullback | 488 | 38% | 36% | 1.24% | -0.03R | -0.4 | +0.08R | -0.31R (144.0) |
| impulse candle extreme / 1R | 525 | 55% | 50% | 3.05% | +0.07R | +1.6 | +0.11R | -0.02R (152.0) |
| impulse candle extreme / 2R | 525 | 40% | 33% | 3.05% | +0.16R | +2.5 | +0.21R | +0.03R (152.0) |
| impulse candle extreme / 3R | 525 | 33% | 25% | 3.05% | +0.24R | +3.0 | +0.31R | +0.09R (152.0) |
| impulse candle extreme / the low before the pullback | 374 | 56% | 49% | 2.76% | +0.15R | +2.1 | +0.24R | -0.06R (115.0) |

## ETH 4h — Shorts (bearish gaps): 1111 gaps, 86% revisited within 48 candles (2016-07-12 → 2026-12-03)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 974 | 31% | 33% | 1.38% | -0.09R | -2.0 | -0.11R | -0.04R (297.0) |
| Impulse volume ≥ 150 | 482 | 33% | 33% | 1.83% | -0.01R | -0.2 | -0.06R | +0.08R (158.0) |
| Impulse volume ≥ 250 | 208 | 32% | 33% | 2.52% | -0.04R | -0.4 | -0.04R | -0.04R (71.0) |
| Impulse volume < 150 | 492 | 29% | 33% | 1.04% | -0.17R | -2.7 | -0.16R | -0.18R (139.0) |
| Impulse body ≥ 2 ATR | 159 | 30% | 33% | 2.98% | -0.11R | -1.0 | -0.15R | -0.05R (57.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 147 | 29% | 33% | 3.09% | -0.14R | -1.3 | -0.22R | +0.00R (54.0) |
| With the daily trend | 534 | 30% | 33% | 1.51% | -0.13R | -2.1 | -0.12R | -0.14R (166.0) |
| Against the daily trend | 438 | 32% | 33% | 1.27% | -0.06R | -0.8 | -0.12R | +0.09R (131.0) |
| Volume ≥ 150, with the daily trend | 268 | 32% | 33% | 1.94% | -0.04R | -0.5 | +0.01R | -0.14R (96.0) |
| Volume ≥ 150, against the daily trend | 213 | 34% | 33% | 1.63% | +0.01R | +0.1 | -0.16R | +0.43R (62.0) |
| Volume ≥ 150, right side of the EMA 200 | 336 | 34% | 33% | 1.92% | -0.01R | -0.1 | -0.01R | -0.01R (113.0) |
| Volume ≥ 150, revisited within 6 candles | 388 | 31% | 33% | 1.81% | -0.09R | -1.3 | -0.13R | -0.02R (126.0) |
| Volume ≥ 150, revisited after 6+ candles | 94 | 44% | 33% | 1.94% | +0.30R | +1.9 | +0.20R | +0.48R (32.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 482 | 46% | 50% | 1.83% | -0.10R | -2.2 | -0.11R | -0.08R (158.0) |
| far edge of the box / 2R | 482 | 33% | 33% | 1.83% | -0.01R | -0.2 | -0.06R | +0.08R (158.0) |
| far edge of the box / 3R | 482 | 23% | 25% | 1.83% | -0.07R | -1.0 | -0.12R | +0.03R (158.0) |
| far edge of the box / the low before the pullback | 456 | 32% | 33% | 1.76% | +0.07R | +0.7 | -0.04R | +0.28R (150.0) |
| impulse candle extreme / 1R | 481 | 51% | 50% | 4.24% | +0.03R | +0.6 | +0.02R | +0.04R (157.0) |
| impulse candle extreme / 2R | 481 | 34% | 33% | 4.24% | +0.04R | +0.7 | +0.00R | +0.13R (157.0) |
| impulse candle extreme / 3R | 481 | 27% | 25% | 4.24% | +0.11R | +1.3 | +0.04R | +0.25R (157.0) |
| impulse candle extreme / the low before the pullback | 365 | 47% | 48% | 4.20% | +0.02R | +0.3 | -0.04R | +0.15R (115.0) |

## ETH 4h — Longs (bullish gaps): 1217 gaps, 85% revisited within 48 candles (2016-07-11 → 2026-12-01)

Stop at the far edge of the box, target 2R:

| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| All gaps | 1090 | 30% | 33% | 1.36% | -0.13R | -3.2 | -0.08R | -0.27R (307.0) |
| Impulse volume ≥ 150 | 515 | 33% | 33% | 1.70% | -0.05R | -0.9 | -0.02R | -0.13R (157.0) |
| Impulse volume ≥ 250 | 208 | 40% | 33% | 2.25% | +0.16R | +1.5 | +0.18R | +0.11R (57.0) |
| Impulse volume < 150 | 575 | 28% | 33% | 1.11% | -0.21R | -3.7 | -0.14R | -0.41R (150.0) |
| Impulse body ≥ 2 ATR | 166 | 36% | 33% | 2.76% | +0.03R | +0.3 | +0.10R | -0.12R (49.0) |
| Volume ≥ 150 and body ≥ 2 ATR | 155 | 37% | 33% | 2.82% | +0.09R | +0.8 | +0.16R | -0.08R (44.0) |
| With the daily trend | 618 | 32% | 33% | 1.39% | -0.10R | -1.8 | -0.08R | -0.17R (164.0) |
| Against the daily trend | 467 | 29% | 33% | 1.27% | -0.18R | -2.9 | -0.09R | -0.38R (143.0) |
| Volume ≥ 150, with the daily trend | 310 | 34% | 33% | 1.71% | -0.02R | -0.2 | -0.04R | +0.05R (87.0) |
| Volume ≥ 150, against the daily trend | 200 | 31% | 33% | 1.70% | -0.11R | -1.2 | +0.02R | -0.36R (70.0) |
| Volume ≥ 150, right side of the EMA 200 | 370 | 35% | 33% | 1.70% | +0.02R | +0.3 | +0.02R | +0.01R (104.0) |
| Volume ≥ 150, revisited within 6 candles | 403 | 33% | 33% | 1.68% | -0.06R | -0.8 | -0.03R | -0.10R (123.0) |
| Volume ≥ 150, revisited after 6+ candles | 112 | 33% | 33% | 1.84% | -0.05R | -0.3 | +0.04R | -0.25R (34.0) |

Impulse volume ≥ 150, by exit:

| Stop / target | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |
|---|---|---|---|---|---|---|---|---|
| far edge of the box / 1R | 515 | 44% | 50% | 1.70% | -0.15R | -3.4 | -0.13R | -0.20R (157.0) |
| far edge of the box / 2R | 515 | 33% | 33% | 1.70% | -0.05R | -0.9 | -0.02R | -0.13R (157.0) |
| far edge of the box / 3R | 515 | 27% | 25% | 1.70% | +0.05R | +0.6 | +0.12R | -0.12R (157.0) |
| far edge of the box / the low before the pullback | 488 | 35% | 34% | 1.65% | +0.09R | +0.8 | +0.21R | -0.17R (149.0) |
| impulse candle extreme / 1R | 515 | 51% | 50% | 3.90% | -0.01R | -0.1 | +0.03R | -0.10R (157.0) |
| impulse candle extreme / 2R | 515 | 37% | 33% | 3.90% | +0.06R | +0.9 | +0.19R | -0.24R (157.0) |
| impulse candle extreme / 3R | 515 | 32% | 25% | 3.90% | +0.24R | +2.9 | +0.38R | -0.08R (157.0) |
| impulse candle extreme / the low before the pullback | 366 | 49% | 47% | 3.65% | +0.09R | +1.1 | +0.16R | -0.10R (100.0) |
