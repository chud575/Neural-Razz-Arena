"""
Python twin of pine/leg_extension_fade.pine: after a finished 1h impulse leg of >= 5 %, fade its extension with limit
orders at 1.25x and 1.5x of the leg (measured from the leg's start), target the leg's start, stop at 2x.
One setup at a time; a newer leg replaces a setup with no entry yet. Conservative candle rules as in the Pine script.
Fees: Bybit VIP 3 futures (maker entries and target, taker stop) + funding. P&L in % of the entry price.

    python leg_extension_fade.py <data_dir>   -> results/leg_extension_fade.md
"""
import sys

import numpy as np
import pandas as pd

from impulse_study import find_legs

D = sys.argv[1]
MINPCT, L1, L2, STOPX, TGTX = 5.0, 1.25, 1.5, 2.0, 0.0
MAKER, TAKER, FUND = 0.014, 0.035, 0.01


def run(coin, dirs=(1,), stop=True, l1=L1, l2=L2, stopx=STOPX):
    df = pd.read_csv(f"{D}/{coin}_1h.csv", index_col=0, parse_dates=True)
    df = df[(df[["open", "high", "low", "close"]] > 0).all(axis=1)]
    o, h, l, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    t, n = df.index, len(df)
    legs = {ci: (sP, eP, d) for sB, eB, sP, eP, d, ci in find_legs(h, l, c) if abs(eP - sP) / sP * 100 >= MINPCT and d in dirs}
    out, stats = [], dict(setups=0, no_entry=0, replaced=0, skipped=0)
    su = None
    for i in range(n):
        if su is not None and i > su["bar0"]:
            td = -su["d"]
            hi, lo = (h[i], l[i]) if td == -1 else (-l[i], -h[i])            # mirrored so that "up" is always adverse
            op = o[i] if td == -1 else -o[i]
            if not su["nomore"]:
                for k, lv in ((0, su["l1"]), (1, su["l2"])):
                    if su["e"][k] is None and (not stop or (l1, l2)[k] < stopx) and hi >= lv:
                        su["e"][k], su["t"][k], su["open"][k] = max(op, lv), i, True
            def close(k, p, win):
                e = su["e"][k]
                gross = (e - p) / abs(e) * 100
                fee = MAKER + (MAKER if win else TAKER) + td * FUND * (i - su["t"][k]) / 8
                out.append(dict(coin=coin, time=t[i], leg=su["d"], entry=k + 1, win=int(win), pct=gross - fee, R=(gross - fee) / ((su["stp"] - e) / abs(e) * 100), hours=i - su["t"][k], leg_pct=su["pct"], sd=(su["stp"] - e) / abs(e), td=(e - su["tgt"]) / abs(e)))
                su["open"][k] = False
            if stop and any(su["open"]) and hi >= su["stp"]:
                p = max(op, su["stp"])
                for k in (0, 1):
                    if su["open"][k]:
                        close(k, p, False)
                su = None
            elif lo <= su["tgt"]:
                p = min(op, su["tgt"])
                for k in (0, 1):
                    if su["open"][k] and su["t"][k] < i:
                        close(k, p, True)
                su["nomore"] = True
                if not any(su["open"]):
                    if su["e"] == [None, None]:
                        stats["no_entry"] += 1
                    su = None
        if i in legs:
            sP, eP, d = legs[i]
            if su is not None and any(x is not None for x in su["e"]):
                stats["skipped"] += 1
            else:
                if su is not None:
                    stats["replaced"] += 1
                m = -1 if d == -1 else 1                                     # mirror prices for legs down
                f = lambda x: m * (sP + x * (eP - sP))
                su = dict(d=d, bar0=i, l1=f(l1), l2=f(l2), stp=f(stopx), tgt=f(TGTX), e=[None, None], t=[None, None], open=[False, False], nomore=False, pct=abs(eP - sP) / sP * 100)
                stats["setups"] += 1
    return pd.DataFrame(out), stats


L = ["# Leg Extension Fade — Python twin of pine/leg_extension_fade.pine (python/leg_extension_fade.py)\n",
     "1h candles (Coinbase). Finished impulse legs of ≥ 5 %; limit entries at 1.25× and 1.5× of the leg, target the leg's start, stop at 2×. P&L per entry in % of price after Bybit VIP 3 fees.\n"]


def table(x, stats, title):
    L.append(f"\n### {title}\n\nSetups {stats['setups']}; fell to the target with no entry {stats['no_entry']}; replaced by a newer leg {stats['replaced']}; legs skipped while in a trade {stats['skipped']}.\n")
    if len(x) == 0:
        return
    L.append("| | Trades | Target | Stop | Win rate | Avg per trade | Avg R | Total % | 2016–19 | 2020–22 | 2023–26 | Median hours |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    for nm, g in (("Entry 1", x[x.entry == 1]), ("Entry 2", x[x.entry == 2]), ("Both", x)):
        if len(g) == 0:
            continue
        y = g.time.dt.year
        L.append(f"| {nm} | {len(g)} | {g.win.sum()} | {(1 - g.win).sum()} | {g.win.mean()*100:.0f}% | {g.pct.mean():+.2f}% | {g.R.mean():+.2f}R | {g.pct.sum():+.0f}% | "
                 + " | ".join(f"{g[(y >= a) & (y <= b)].pct.mean():+.2f}% ({((y >= a) & (y <= b)).sum()})" for a, b in ((2016, 2019), (2020, 2022), (2023, 2026))) + f" | {g.hours.median():.0f} |")
    s = x.groupby("time").pct.sum()
    eq = s.cumsum()
    L.append(f"\nt-statistic of the per-trade average: {x.pct.mean() / x.pct.std() * np.sqrt(len(x)):+.1f}. Deepest drawdown {(eq - eq.cummax()).min():.0f}% (sum of both entries, in % of price). Last 20 trades: average {x.tail(20).pct.mean():+.2f}%.")


for coin in ("btc", "eth"):
    L.append(f"\n## {coin.upper()}")
    table(*run(coin), "Legs up → shorts (the script's default)")
    table(*run(coin, dirs=(-1,)), "Legs down → longs (mirror image)")
    table(*run(coin, stopx=3.0), "Legs up → shorts, stop at 3×")
open("results/leg_extension_fade.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
