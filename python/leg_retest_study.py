"""
"Back to the extreme": enter in the leg's direction at the close of the candle that confirms a 5 % 1h impulse leg has
finished (price has usually given back about 40 % of the leg by then), stop at the leg's start (0x), target at the
leg's extreme (1.0x) or a little beyond. Uses the candle rules, fees and random-entry baseline of leg_breakout_study.py.

    python leg_retest_study.py <data_dir>   -> results/leg_retest_study.md
"""
import sys

import numpy as np
import pandas as pd

import leg_breakout_study as B

L = ["# Back to the extreme after a finished 1h impulse leg (python/leg_retest_study.py)\n",
     "Entry at the confirmation close, stop at the leg's start. R after Bybit VIP 3 fees. Baseline = random entry times with the same direction and the same stop / target distances.\n",
     "| Side | Coin | Target | Stop | Trades | Win | Baseline win | Median risk | Avg R | Baseline R | Edge | t | In-sample R | Out-of-sample R (trades) | 2016–19 | 2020–22 | 2023–26 |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for tgt in (1.0, 1.25, 1.5):
    for stp in (0.0, 0.25):
        rows = []
        for coin in ("btc", "eth"):
            X = B.prep(coin)
            for ci, sP, eP, d in X["legs"]:
                if ci >= X["n"] - 2:
                    continue
                O, H, Lo, C = X[d]
                f = lambda v: d * (sP + v * (eP - sP))
                e, ls, lt = C[ci], f(stp), f(tgt)
                if not (ls < e < lt) or (lt - e) < 0.15 * (e - ls):
                    continue
                pct, w, k = B.exit_sim(X, d, ci + 1, e, ls, lt, True)
                # the entry is at the previous close, so the first candle counts in full: redo with the target allowed on it
                hi, lo = H[ci + 1:ci + 1 + B.HOR], Lo[ci + 1:ci + 1 + B.HOR]
                s, g = lo <= ls, hi >= lt
                si = int(np.argmax(s)) if s.any() else 10 ** 9
                gi = int(np.argmax(g)) if g.any() else 10 ** 9
                if si == gi == 10 ** 9:
                    continue
                win = gi < si
                kk = min(si, gi)
                px = lt if win else min(O[ci + 1 + kk], ls)
                pct = (px - e) / abs(e) * 100 - B.TAKER - (B.MAKER if win else B.TAKER) - d * B.FUND * (kk + 1) / 8
                risk = (e - ls) / abs(e) * 100
                rows.append(dict(coin=coin, time=X["t"][ci], d=d, pct=pct, R=pct / risk, win=int(win), risk=risk, sd=(e - ls) / abs(e), td=(lt - e) / abs(e)))
        tr = pd.DataFrame(rows)
        for side, d in (("legs up → long", 1), ("legs down → short", -1)):
            for coin in ("btc", "eth"):
                x = tr[(tr.d == d) & (tr.coin == coin)].sort_values("time")
                b = B.baseline(x, 5)
                cut = B.split(coin)
                y = x.time.dt.year
                L.append(f"| {side} | {coin.upper()} | {tgt}× | {stp}× | {len(x)} | {x.win.mean()*100:.0f}% | {(b.R > 0).mean()*100:.0f}% | {x.risk.median():.1f}% | {x.R.mean():+.2f}R | {b.R.mean():+.2f}R | {x.R.mean() - b.R.mean():+.2f}R | "
                         f"{x.R.mean() / x.R.std() * np.sqrt(len(x)):+.1f} | {x[x.time < cut].R.mean():+.2f}R | {x[x.time >= cut].R.mean():+.2f}R ({(x.time >= cut).sum()}) | "
                         + " | ".join(f"{x[(y >= a) & (y <= z)].R.mean():+.2f}R" for a, z in ((2016, 2019), (2020, 2022), (2023, 2026))) + " |")
open("results/leg_retest_study.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
