# 1h impulse legs of 5 % or more — pivots, and fail-or-double (python/leg_5pct_study.py)


## BTC — 993 legs of ≥ 5% since 2016-01-06

### Last 50 resolved legs (2025-12-15 → 2026-12-03)

| | Legs | Avg leg size | Leg start is itself a pivot | Last pivot was beyond the start | …by (median) | Nearest pivot beyond the start: median distance | …as share of the leg | Middle half of cases | …bars before the leg |
|---|---|---|---|---|---|---|---|---|---|
| All | 50 | 7.3% | 62% | 64% | 1.02% | 0.98% | 16% | 0.37% – 2.73% | 19 |
| Legs up (pivot below) | 27 | 7.3% | 67% | 59% | 1.21% | 0.96% | 17% | 0.40% – 1.86% | 18 |
| Legs down (pivot above) | 23 | 7.4% | 57% | 70% | 0.88% | 0.99% | 15% | 0.32% – 3.57% | 20 |

| | Resolved | Doubled first | Failed first | Hours to resolve (avg / median) | …when doubled | …when failed | New extreme before failing | Reached 1.25× | Reached 1.5× | Deepest pullback before a double (median) | Doubled without pulling back 50% |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All | 50 | 44% | 56% | 246 / 118 | 214 / 142 | 271 / 74 | 68% | 58% | 52% | 54% | 45% of doubles |
| Legs up | 27 | 37% | 63% | 288 / 123 | 298 / 182 | 282 / 92 | 63% | 52% | 44% | 59% | 30% of doubles |
| Legs down | 23 | 52% | 48% | 196 / 113 | 145 / 142 | 252 / 71 | 74% | 65% | 61% | 46% | 58% of doubles |

Trade at the confirmation close (stop at the leg start, target the double): 50 trades, typical risk 4.7%, typical reward:risk 1.9:1, won 44% (the distances alone predict 35%), average +0.29R = +1.07% per trade after fees, total +53%.

### All legs (for comparison)

| | Legs | Avg leg size | Leg start is itself a pivot | Last pivot was beyond the start | …by (median) | Nearest pivot beyond the start: median distance | …as share of the leg | Middle half of cases | …bars before the leg |
|---|---|---|---|---|---|---|---|---|---|
| All | 993 | 9.5% | 60% | 66% | 1.45% | 1.42% | 16% | 0.59% – 3.08% | 19 |
| Legs up (pivot below) | 512 | 9.3% | 60% | 69% | 1.39% | 1.37% | 16% | 0.61% – 2.86% | 18 |
| Legs down (pivot above) | 481 | 9.6% | 61% | 62% | 1.56% | 1.54% | 17% | 0.54% – 3.31% | 19 |

| | Resolved | Doubled first | Failed first | Hours to resolve (avg / median) | …when doubled | …when failed | New extreme before failing | Reached 1.25× | Reached 1.5× | Deepest pullback before a double (median) | Doubled without pulling back 50% |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All | 991 | 37% | 63% | 213 / 99 | 241 / 136 | 197 / 81 | 70% | 56% | 48% | 58% | 39% of doubles |
| Legs up | 512 | 43% | 57% | 187 / 104 | 228 / 142 | 156 / 80 | 75% | 60% | 52% | 56% | 41% of doubles |
| Legs down | 479 | 31% | 69% | 241 / 94 | 261 / 117 | 232 / 81 | 66% | 53% | 44% | 61% | 35% of doubles |

Trade at the confirmation close (stop at the leg start, target the double): 990 trades, typical risk 5.3%, typical reward:risk 2.0:1, won 37% (the distances alone predict 34%), average +0.06R = +0.21% per trade after fees, total +211%.
- 2016–2019: 425 legs, doubled first 38%, median hours 86.
- 2020–2022: 304 legs, doubled first 36%, median hours 104.
- 2023–2026: 262 legs, doubled first 37%, median hours 124.
- Still unresolved: 2 (2026-11-23 down, 2026-12-03 down).

By leg size (all history): 5–7%: 384 legs, doubled 37%; 7–10%: 304 legs, doubled 35%; 10–+%: 303 legs, doubled 39%

## ETH — 1290 legs of ≥ 5% since 2016-06-07

### Last 50 resolved legs (2026-05-23 → 2026-11-30)

| | Legs | Avg leg size | Leg start is itself a pivot | Last pivot was beyond the start | …by (median) | Nearest pivot beyond the start: median distance | …as share of the leg | Middle half of cases | …bars before the leg |
|---|---|---|---|---|---|---|---|---|---|
| All | 50 | 7.7% | 64% | 58% | 1.04% | 0.91% | 13% | 0.42% – 2.05% | 20 |
| Legs up (pivot below) | 25 | 7.5% | 64% | 68% | 0.96% | 0.89% | 14% | 0.67% – 1.61% | 16 |
| Legs down (pivot above) | 25 | 7.9% | 64% | 48% | 1.49% | 0.92% | 12% | 0.36% – 2.30% | 25 |

| | Resolved | Doubled first | Failed first | Hours to resolve (avg / median) | …when doubled | …when failed | New extreme before failing | Reached 1.25× | Reached 1.5× | Deepest pullback before a double (median) | Doubled without pulling back 50% |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All | 50 | 40% | 60% | 190 / 116 | 294 / 201 | 121 / 72 | 64% | 56% | 52% | 65% | 35% of doubles |
| Legs up | 25 | 20% | 80% | 189 / 72 | 484 / 509 | 116 / 42 | 44% | 44% | 40% | 60% | 40% of doubles |
| Legs down | 25 | 60% | 40% | 190 / 167 | 231 / 176 | 130 / 120 | 84% | 68% | 64% | 75% | 33% of doubles |

Trade at the confirmation close (stop at the leg start, target the double): 49 trades, typical risk 4.7%, typical reward:risk 2.1:1, won 41% (the distances alone predict 33%), average +0.29R = +1.10% per trade after fees, total +54%.

### All legs (for comparison)

| | Legs | Avg leg size | Leg start is itself a pivot | Last pivot was beyond the start | …by (median) | Nearest pivot beyond the start: median distance | …as share of the leg | Middle half of cases | …bars before the leg |
|---|---|---|---|---|---|---|---|---|---|
| All | 1290 | 11.2% | 58% | 69% | 1.62% | 1.61% | 17% | 0.72% – 3.66% | 18 |
| Legs up (pivot below) | 647 | 11.5% | 56% | 70% | 1.64% | 1.65% | 17% | 0.73% – 3.52% | 17 |
| Legs down (pivot above) | 643 | 11.0% | 60% | 67% | 1.61% | 1.53% | 17% | 0.71% – 3.76% | 20 |

| | Resolved | Doubled first | Failed first | Hours to resolve (avg / median) | …when doubled | …when failed | New extreme before failing | Reached 1.25× | Reached 1.5× | Deepest pullback before a double (median) | Doubled without pulling back 50% |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All | 1287 | 37% | 63% | 179 / 79 | 208 / 110 | 162 / 65 | 67% | 55% | 46% | 61% | 36% of doubles |
| Legs up | 646 | 39% | 61% | 154 / 79 | 182 / 103 | 136 / 67 | 69% | 57% | 50% | 59% | 37% of doubles |
| Legs down | 641 | 34% | 66% | 203 / 79 | 238 / 120 | 185 / 64 | 64% | 52% | 42% | 63% | 34% of doubles |

Trade at the confirmation close (stop at the leg start, target the double): 1284 trades, typical risk 5.9%, typical reward:risk 2.3:1, won 37% (the distances alone predict 33%), average +0.10R = +0.33% per trade after fees, total +422%.
- 2016–2019: 485 legs, doubled first 37%, median hours 71.
- 2020–2022: 399 legs, doubled first 40%, median hours 73.
- 2023–2026: 403 legs, doubled first 32%, median hours 99.
- Still unresolved: 3 (2026-12-03 down, 2026-12-03 up, 2026-12-03 down).

By leg size (all history): 5–7%: 357 legs, doubled 34%; 7–10%: 407 legs, doubled 39%; 10–+%: 522 legs, doubled 36%
