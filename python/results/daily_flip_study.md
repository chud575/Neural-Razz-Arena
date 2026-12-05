# Daily change of direction, ride the streak (python/daily_flip_study.py)

Daily candles (Coinbase), BTC, ETH, SOL, XRP, AVAX, LTC, LINK, DOGE, ADA; 2016-07-20 → 2026-12-03. Buy the close of an up day that follows a down day; stop at the day's low, trailed to each new day's low. Shorts mirrored. After Bybit VIP 3 fees and funding. In-sample before 2023-09.


## Longs

| Entries | Trades | Profitable | Avg days held | Median risk | Avg per trade | Avg R | t (R) | In-sample R | Out-of-sample R (trades) | BTC R (trades) | ETH R | Other coins R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline: enter every day | 23333 | 27% | 19.9 | 2.3% | +6.40% | +24.76R | +30.7 | +45.75R | +0.01R (10710) | +0.29R (3789) | +0.36R | +36.19R |
| Baseline: every up day | 11203 | 28% | 2.8 | 3.7% | +0.32% | +0.16R | +5.3 | +0.22R | +0.09R (5293) | +0.32R (1964) | +0.38R | +0.06R |
| **The idea: first up day after a down day** | 5867 | 28% | 2.8 | 3.8% | +0.23% | +0.13R | +3.4 | +0.13R | +0.13R (2716) | +0.20R (998) | +0.32R | +0.07R |

One filter at a time (on top of the idea):

| Entries | Trades | Profitable | Avg days held | Median risk | Avg per trade | Avg R | t (R) | In-sample R | Out-of-sample R (trades) | BTC R (trades) | ETH R | Other coins R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Body ≥ 0.5 ATR | 2004 | 31% | 3.0 | 6.0% | +0.18% | +0.08R | +2.5 | +0.09R | +0.08R (936) | +0.24R (356) | +0.19R | +0.02R |
| Body ≥ 1 ATR | 621 | 30% | 3.2 | 8.8% | +0.20% | +0.03R | +0.7 | +0.07R | -0.00R (300) | +0.03R (105) | +0.10R | +0.01R |
| Body < 0.5 ATR | 3863 | 26% | 2.7 | 2.8% | +0.25% | +0.16R | +2.8 | +0.15R | +0.16R (1780) | +0.18R (642) | +0.39R | +0.10R |
| Closes in the top quarter of its range | 3092 | 30% | 3.2 | 5.1% | +0.25% | +0.11R | +3.0 | +0.13R | +0.10R (1399) | +0.17R (529) | +0.21R | +0.08R |
| Engulfs: closes beyond the previous day's open | 2723 | 30% | 3.1 | 4.7% | +0.45% | +0.14R | +3.3 | +0.11R | +0.17R (1254) | +0.20R (514) | +0.20R | +0.10R |
| Closes beyond the previous day's high | 1668 | 30% | 2.9 | 5.6% | +0.43% | +0.12R | +2.4 | +0.15R | +0.08R (753) | +0.16R (334) | +0.21R | +0.08R |
| After 1 opposite day only | 3022 | 28% | 2.7 | 3.7% | +0.49% | +0.17R | +3.0 | +0.17R | +0.17R (1327) | +0.12R (549) | +0.48R | +0.10R |
| After 2+ opposite days | 2845 | 27% | 2.9 | 3.8% | -0.05% | +0.09R | +1.8 | +0.09R | +0.10R (1389) | +0.30R (449) | +0.13R | +0.03R |
| After 3+ opposite days | 1417 | 27% | 3.2 | 3.8% | -0.07% | +0.09R | +1.3 | +0.12R | +0.06R (726) | +0.29R (216) | +0.08R | +0.05R |
| With the trend: beyond the 20-day average | 2763 | 30% | 3.0 | 4.1% | +0.79% | +0.26R | +4.1 | +0.35R | +0.15R (1224) | +0.22R (536) | +0.62R | +0.18R |
| With the trend: beyond the 50-day average | 2764 | 29% | 2.7 | 4.1% | +0.66% | +0.22R | +3.6 | +0.31R | +0.12R (1255) | +0.27R (540) | +0.45R | +0.14R |
| With the trend: beyond the 200-day average | 2728 | 29% | 2.7 | 4.1% | +0.60% | +0.21R | +3.4 | +0.27R | +0.14R (1252) | +0.22R (596) | +0.52R | +0.10R |
| 50-day average beyond the 200-day | 2834 | 28% | 3.0 | 4.1% | +0.49% | +0.21R | +3.1 | +0.28R | +0.12R (1311) | +0.22R (596) | +0.47R | +0.12R |
| Against the trend: wrong side of the 50-day average | 3103 | 26% | 2.9 | 3.5% | -0.16% | +0.05R | +1.1 | -0.03R | +0.15R (1461) | +0.13R (458) | +0.16R | +0.01R |
| Week is going the same way (close beyond the week's open) | 3236 | 30% | 3.0 | 4.1% | +0.62% | +0.21R | +3.6 | +0.17R | +0.25R (1508) | +0.15R (582) | +0.41R | +0.17R |
| Volume ≥ 1.5× its 20-day average | 798 | 30% | 2.9 | 7.9% | -0.43% | -0.02R | -0.5 | -0.00R | -0.04R (404) | -0.15R (116) | -0.03R | +0.00R |
| Closes at a new 20-day extreme | 264 | 31% | 3.2 | 7.8% | +1.22% | +0.16R | +1.6 | +0.20R | +0.10R (113) | +0.25R (63) | +0.36R | +0.06R |
| Risk ≤ 3% | 2249 | 24% | 2.3 | 1.9% | +0.46% | +0.29R | +3.2 | +0.31R | +0.27R (1186) | +0.36R (552) | +0.63R | +0.16R |
| Risk > 5% | 2036 | 31% | 3.0 | 7.3% | -0.05% | +0.01R | +0.3 | +0.00R | +0.01R (838) | -0.02R (214) | +0.05R | +0.00R |

Combinations:

| Entries | Trades | Profitable | Avg days held | Median risk | Avg per trade | Avg R | t (R) | In-sample R | Out-of-sample R (trades) | BTC R (trades) | ETH R | Other coins R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Body ≥ 1 ATR + beyond the 50-day average | 399 | 31% | 3.1 | 8.5% | +0.86% | +0.08R | +1.2 | +0.13R | +0.03R (194) | -0.01R (70) | +0.18R | +0.07R |
| Body ≥ 1 ATR + closes beyond the previous day's high | 555 | 31% | 3.2 | 8.7% | +0.51% | +0.06R | +1.2 | +0.11R | +0.01R (271) | +0.06R (95) | +0.12R | +0.04R |
| Body ≥ 1 ATR + new 20-day extreme | 200 | 30% | 3.2 | 9.2% | +1.28% | +0.05R | +0.8 | -0.01R | +0.12R (90) | -0.29R (35) | +0.10R | +0.13R |
| Closes beyond the previous day's high + beyond the 50-day average | 952 | 31% | 2.9 | 5.9% | +0.83% | +0.20R | +2.7 | +0.27R | +0.11R (427) | +0.26R (213) | +0.26R | +0.16R |
| Closes beyond the previous day's high + week same way + beyond the 50-day average | 817 | 31% | 3.0 | 6.1% | +0.93% | +0.21R | +2.6 | +0.24R | +0.17R (343) | +0.22R (184) | +0.29R | +0.18R |
| Body ≥ 0.5 ATR + top quarter + beyond the 50- and 200-day averages | 631 | 33% | 3.1 | 6.8% | +0.81% | +0.17R | +2.6 | +0.21R | +0.12R (277) | +0.21R (146) | +0.41R | +0.06R |
| Body ≥ 1 ATR + risk ≤ 5% | 62 | 27% | 3.0 | 4.3% | +0.01% | +0.10R | +0.5 | +0.09R | +0.10R (35) | +0.32R (32) | +1.05R | -0.37R |

Same filters WITHOUT requiring the change of direction (any up day):

| Entries | Trades | Profitable | Avg days held | Median risk | Avg per trade | Avg R | t (R) | In-sample R | Out-of-sample R (trades) | BTC R (trades) | ETH R | Other coins R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Body ≥ 1 ATR | 1462 | 34% | 3.2 | 8.3% | +0.78% | +0.13R | +3.6 | +0.11R | +0.15R (698) | +0.19R (255) | +0.14R | +0.11R |
| Body ≥ 1 ATR + new 20-day extreme | 754 | 35% | 3.3 | 8.6% | +1.23% | +0.17R | +3.3 | +0.16R | +0.18R (353) | +0.26R (143) | +0.14R | +0.15R |
| Closes beyond the previous day's high + beyond the 50-day average | 3149 | 31% | 2.9 | 5.3% | +0.81% | +0.21R | +4.9 | +0.26R | +0.14R (1457) | +0.49R (668) | +0.26R | +0.09R |

The idea by year (all coins): 2016: 53 trades, +0.38R; 2017: 250 trades, +1.53R; 2018: 297 trades, +0.16R; 2019: 323 trades, +0.17R; 2020: 511 trades, +0.12R; 2021: 422 trades, +0.10R; 2022: 751 trades, -0.11R; 2023: 822 trades, +0.03R; 2024: 855 trades, +0.21R; 2025: 819 trades, +0.08R; 2026: 764 trades, -0.02R.
Share of the total R that comes from the best 5% of trades: 310% (total +779R). Longest run of losing trades on BTC: 27.

## Shorts

| Entries | Trades | Profitable | Avg days held | Median risk | Avg per trade | Avg R | t (R) | In-sample R | Out-of-sample R (trades) | BTC R (trades) | ETH R | Other coins R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline: enter every day | 23306 | 24% | 19.8 | 2.1% | -7.59% | -30.62R | -30.5 | -56.63R | +0.11R (10683) | +0.14R (3786) | +0.22R | -45.05R |
| Baseline: every down day | 11162 | 30% | 2.7 | 3.7% | +0.05% | +0.11R | +5.7 | +0.10R | +0.12R (5370) | +0.13R (1823) | +0.19R | +0.09R |
| **The idea: first down day after an up day** | 5857 | 31% | 2.7 | 3.7% | +0.14% | +0.15R | +5.4 | +0.10R | +0.21R (2702) | +0.18R (997) | +0.20R | +0.13R |

One filter at a time (on top of the idea):

| Entries | Trades | Profitable | Avg days held | Median risk | Avg per trade | Avg R | t (R) | In-sample R | Out-of-sample R (trades) | BTC R (trades) | ETH R | Other coins R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Body ≥ 0.5 ATR | 1964 | 33% | 3.0 | 6.0% | -0.18% | +0.01R | +0.4 | -0.03R | +0.06R (886) | +0.05R (314) | -0.09R | +0.02R |
| Body ≥ 1 ATR | 527 | 36% | 3.4 | 9.1% | +0.47% | +0.09R | +2.4 | +0.05R | +0.14R (227) | +0.01R (100) | +0.05R | +0.12R |
| Body < 0.5 ATR | 3892 | 30% | 2.5 | 2.7% | +0.30% | +0.22R | +5.5 | +0.16R | +0.29R (1816) | +0.25R (683) | +0.33R | +0.19R |
| Closes in the top quarter of its range | 2417 | 33% | 2.9 | 5.2% | -0.06% | +0.03R | +1.4 | -0.03R | +0.11R (1172) | -0.04R (352) | +0.04R | +0.05R |
| Engulfs: closes beyond the previous day's open | 2776 | 32% | 2.8 | 4.5% | +0.05% | +0.09R | +3.1 | +0.04R | +0.14R (1310) | +0.12R (460) | +0.18R | +0.06R |
| Closes beyond the previous day's high | 1546 | 32% | 2.9 | 5.7% | -0.02% | +0.05R | +1.7 | +0.03R | +0.08R (714) | +0.14R (255) | +0.07R | +0.03R |
| After 1 opposite day only | 3017 | 31% | 2.6 | 3.7% | +0.11% | +0.13R | +3.4 | +0.11R | +0.16R (1360) | +0.14R (494) | +0.10R | +0.14R |
| After 2+ opposite days | 2840 | 31% | 2.7 | 3.7% | +0.18% | +0.17R | +4.2 | +0.09R | +0.27R (1342) | +0.22R (503) | +0.30R | +0.13R |
| After 3+ opposite days | 1333 | 32% | 2.7 | 3.8% | +0.08% | +0.09R | +1.6 | +0.08R | +0.10R (664) | +0.19R (225) | +0.04R | +0.08R |
| With the trend: beyond the 20-day average | 3129 | 32% | 2.8 | 3.8% | +0.38% | +0.24R | +5.7 | +0.18R | +0.31R (1485) | +0.28R (477) | +0.26R | +0.23R |
| With the trend: beyond the 50-day average | 3094 | 33% | 2.8 | 3.7% | +0.42% | +0.26R | +6.0 | +0.19R | +0.35R (1443) | +0.42R (458) | +0.36R | +0.21R |
| With the trend: beyond the 200-day average | 3114 | 32% | 2.7 | 3.6% | +0.19% | +0.18R | +4.6 | +0.10R | +0.26R (1437) | +0.22R (401) | +0.22R | +0.16R |
| 50-day average beyond the 200-day | 3014 | 31% | 2.7 | 3.5% | +0.12% | +0.13R | +3.6 | +0.07R | +0.20R (1385) | +0.14R (399) | +0.21R | +0.11R |
| Against the trend: wrong side of the 50-day average | 2763 | 28% | 2.5 | 3.7% | -0.17% | +0.03R | +0.8 | -0.00R | +0.06R (1259) | -0.02R (539) | +0.05R | +0.03R |
| Week is going the same way (close beyond the week's open) | 3333 | 31% | 2.7 | 3.9% | +0.08% | +0.13R | +3.8 | +0.03R | +0.25R (1562) | +0.20R (537) | +0.18R | +0.10R |
| Volume ≥ 1.5× its 20-day average | 794 | 31% | 3.0 | 7.3% | -0.56% | -0.00R | -0.0 | -0.05R | +0.07R (350) | +0.04R (129) | -0.12R | +0.02R |
| Closes at a new 20-day extreme | 168 | 36% | 3.3 | 8.2% | -0.04% | +0.08R | +1.2 | -0.05R | +0.31R (62) | -0.01R (29) | +0.16R | +0.09R |
| Risk ≤ 3% | 2315 | 29% | 2.4 | 1.9% | +0.55% | +0.37R | +5.7 | +0.28R | +0.45R (1180) | +0.31R (596) | +0.50R | +0.35R |
| Risk > 5% | 1894 | 32% | 3.0 | 7.4% | -0.48% | -0.05R | -2.4 | -0.08R | +0.01R (706) | -0.13R (176) | -0.06R | -0.04R |

Combinations:

| Entries | Trades | Profitable | Avg days held | Median risk | Avg per trade | Avg R | t (R) | In-sample R | Out-of-sample R (trades) | BTC R (trades) | ETH R | Other coins R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Body ≥ 1 ATR + beyond the 50-day average | 301 | 39% | 3.6 | 9.1% | +1.03% | +0.16R | +3.0 | +0.06R | +0.30R (126) | +0.18R (51) | +0.10R | +0.17R |
| Body ≥ 1 ATR + closes beyond the previous day's high | 441 | 37% | 3.3 | 9.1% | +0.49% | +0.09R | +2.2 | +0.05R | +0.14R (190) | +0.02R (87) | +0.06R | +0.11R |
| Body ≥ 1 ATR + new 20-day extreme | 116 | 36% | 3.5 | 9.7% | +0.33% | +0.11R | +1.5 | -0.00R | +0.33R (40) | +0.08R (24) | +0.23R | +0.10R |
| Closes beyond the previous day's high + beyond the 50-day average | 943 | 34% | 3.0 | 5.7% | +0.22% | +0.11R | +2.3 | +0.10R | +0.12R (422) | +0.24R (142) | +0.26R | +0.05R |
| Closes beyond the previous day's high + week same way + beyond the 50-day average | 819 | 33% | 3.0 | 5.9% | +0.02% | +0.07R | +1.4 | +0.02R | +0.13R (366) | +0.16R (124) | +0.29R | +0.00R |
| Body ≥ 0.5 ATR + top quarter + beyond the 50- and 200-day averages | 561 | 34% | 3.2 | 6.7% | +0.10% | +0.04R | +1.0 | -0.01R | +0.12R (240) | -0.05R (81) | +0.07R | +0.05R |
| Body ≥ 1 ATR + risk ≤ 5% | 70 | 37% | 3.2 | 4.1% | +0.88% | +0.19R | +1.4 | +0.21R | +0.18R (40) | +0.15R (34) | -0.12R | +0.33R |

Same filters WITHOUT requiring the change of direction (any down day):

| Entries | Trades | Profitable | Avg days held | Median risk | Avg per trade | Avg R | t (R) | In-sample R | Out-of-sample R (trades) | BTC R (trades) | ETH R | Other coins R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Body ≥ 1 ATR | 1178 | 34% | 3.3 | 9.4% | -0.06% | +0.04R | +1.7 | +0.02R | +0.06R (535) | +0.01R (216) | +0.05R | +0.04R |
| Body ≥ 1 ATR + new 20-day extreme | 462 | 34% | 3.5 | 10.7% | -0.14% | +0.05R | +1.3 | +0.05R | +0.04R (203) | +0.12R (81) | +0.13R | +0.01R |
| Closes beyond the previous day's high + beyond the 50-day average | 3173 | 31% | 2.9 | 5.4% | +0.01% | +0.06R | +2.5 | +0.15R | -0.02R (1614) | +0.17R (432) | +0.25R | +0.01R |

The idea by year (all coins): 2016: 52 trades, +0.61R; 2017: 249 trades, -0.08R; 2018: 300 trades, +0.51R; 2019: 324 trades, +0.29R; 2020: 508 trades, +0.01R; 2021: 423 trades, -0.16R; 2022: 750 trades, +0.11R; 2023: 827 trades, -0.02R; 2024: 847 trades, +0.07R; 2025: 823 trades, +0.15R; 2026: 754 trades, +0.59R.
Share of the total R that comes from the best 5% of trades: 229% (total +886R). Longest run of losing trades on BTC: 26.
