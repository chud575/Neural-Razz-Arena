"""
"Several bars inside the Keltner Channel, then a meaningful breakout."

Keltner Channel = TradingView defaults: EMA(20) +/- 2 x ATR(10).
Quiet stretch: N or more consecutive candles that stay entirely inside the channel (high below the upper band and
low above the lower band). Box = the highest high and lowest low of that stretch.
Breakout: the next candle CLOSES outside the channel and outside the box -> enter at that close, in that direction.
Exits tested:
    A  stop at the middle of the box, target 2 x the risk
    B  stop at the far side of the box, target 1 x the box height beyond the box edge
    C  stop at the middle of the box, then ride: out on the first close back across the EMA(20)
Fees: Bybit VIP 3 futures (taker entry, maker target, taker stop / close) + funding. R = entry risk.
"Distances predict" = the win rate a coin flip gives for that stop and target, before fees.
Baseline for C: the same exit from random candles (same direction, same stop distance in %).
In-sample = first 70 % of the candles of each file.

    python kc_squeeze_study.py <data_dir> btc_15m btc_1h ...   -> results/kc_squeeze_study.md
"""
import sys

import numpy as np
import pandas as pd

D, FILES = sys.argv[1], sys.argv[2:]
TAKER, MAKER, FUND = 0.035, 0.014, 0.01
HOR = 3000
rng = np.random.default_rng(11)


def kc(h, l, c):
    ema = pd.Series(c).ewm(span=20, adjust=False).mean().to_numpy()
    pc = np.r_[c[0], c[:-1]]
    tr = np.maximum(h - l, np.maximum(abs(h - pc), abs(l - pc)))
    atr = pd.Series(tr).ewm(alpha=1 / 10, adjust=False).mean().to_numpy()          # Wilder, as ta.atr
    return ema, ema + 2 * atr, ema - 2 * atr, atr


def exit_fixed(o, h, l, c, i, d, e, stp, tgt, hpb):
    for k in range(i + 1, min(len(c), i + HOR)):
        if (l[k] <= stp) if d == 1 else (h[k] >= stp):
            px = min(o[k], stp) if d == 1 else max(o[k], stp)
            return d * (px - e) / e * 100 - 2 * TAKER - d * FUND * (k - i) * hpb / 8, 0, k - i
        if (h[k] >= tgt) if d == 1 else (l[k] <= tgt):
            return d * (tgt - e) / e * 100 - TAKER - MAKER - d * FUND * (k - i) * hpb / 8, 1, k - i
    return None


def exit_ride(o, h, l, c, ema, i, d, e, stp, hpb):
    for k in range(i + 1, min(len(c), i + HOR)):
        if (l[k] <= stp) if d == 1 else (h[k] >= stp):
            px = min(o[k], stp) if d == 1 else max(o[k], stp)
            return d * (px - e) / e * 100 - 2 * TAKER - d * FUND * (k - i) * hpb / 8, 0, k - i
        if (c[k] < ema[k]) if d == 1 else (c[k] > ema[k]):
            pct = d * (c[k] - e) / e * 100 - 2 * TAKER - d * FUND * (k - i) * hpb / 8
            return pct, int(pct > 0), k - i
    return None


def study(name):
    df = pd.read_csv(f"{D}/{name}.csv", index_col=0, parse_dates=True)
    df = df[(df[["open", "high", "low", "close"]] > 0).all(axis=1)]
    o, h, l, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    t, n = df.index, len(df)
    hpb = (t[1] - t[0]).total_seconds() / 3600
    ema, up, lo, atr = kc(h, l, c)
    inside = (h < up) & (l > lo)
    run = np.zeros(n, int)
    for i in range(1, n):
        run[i] = run[i - 1] + 1 if inside[i] else 0
    rows = []
    cut = t[int(n * 0.7)]
    cand = np.flatnonzero((run[:-1] >= 5) & ~inside[1:]) + 1                        # first candle after a quiet stretch
    for i in cand:
        if i < 60 or i >= n - 2:
            continue
        r = run[i - 1]
        bh, bl = h[i - r:i].max(), l[i - r:i].min()
        d = 1 if (c[i] > up[i] and c[i] > bh) else -1 if (c[i] < lo[i] and c[i] < bl) else 0
        if d == 0:
            continue
        e, mid, ht = c[i], (bh + bl) / 2, bh - bl
        base = dict(file=name, time=t[i], d=d, run=r, box_pct=ht / e * 100, box_atr=ht / atr[i - 1], brk_atr=abs(c[i] - o[i]) / atr[i - 1], oos=int(t[i] >= cut),
                    ext=d * (e - (bh if d == 1 else bl)) / ht)
        riskA = d * (e - mid)
        for ex, res, risk, exp in (("A", exit_fixed(o, h, l, c, i, d, e, mid, e + d * 2 * riskA, hpb), riskA, 1 / 3),
                                   ("B", exit_fixed(o, h, l, c, i, d, e, bl if d == 1 else bh, (bh + ht) if d == 1 else (bl - ht), hpb), d * (e - (bl if d == 1 else bh)),
                                    d * (e - (bl if d == 1 else bh)) / (2 * ht) if d * ((bh + ht if d == 1 else bl - ht) - e) > 0 else np.nan),
                                   ("C", exit_ride(o, h, l, c, ema, i, d, e, mid, hpb), riskA, np.nan)):
            if res is None or risk <= 0 or (ex == "B" and not exp == exp):
                continue
            pct, w, k = res
            rk = risk / e * 100
            rows.append(dict(base, ex=ex, pct=pct, R=pct / rk, win=w, bars=k, risk=rk, exp=exp * 100))
    tr = pd.DataFrame(rows)
    # baseline for C: random candles, same direction and stop distance
    b = []
    x = tr[tr.ex == "C"]
    for _ in range(3):
        for i, r in zip(rng.integers(60, n - HOR - 2, len(x)), x.itertuples()):
            e = c[i]
            res = exit_ride(o, h, l, c, ema, i, r.d, e, e * (1 - r.d * r.risk / 100), hpb)
            if res:
                b.append(res[0] / r.risk)
    return tr, np.mean(b) if b else np.nan


tt = lambda v: v.mean() / v.std() * np.sqrt(len(v)) if len(v) > 5 and v.std() > 0 else np.nan
L = ["# Quiet stretch inside the Keltner Channel, then a breakout close (python/kc_squeeze_study.py)\n",
     "Keltner Channel EMA(20) ± 2 × ATR(10). Entry at the close of the first candle that closes outside the channel and the box after N+ candles entirely inside. R after Bybit VIP 3 fees.\n"]
ALL = []
for name in FILES:
    tr, baseC = study(name)
    ALL.append(tr)
    L.append(f"\n## {name.replace('_', ' ').upper()} ({tr.time.min().date()} → {tr.time.max().date()})\n")
    L.append("| Quiet candles | Exit | Trades | Win | Distances predict | Median risk | Fees as share of risk | Avg R | Avg % | t | In-sample R | Out-of-sample R (trades) | Longs R | Shorts R | Median candles held |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for nmin in (5, 10, 20, 30, 40):
        for ex in "ABC":
            x = tr[(tr.run >= nmin) & (tr.ex == ex)]
            if len(x) < 20:
                continue
            L.append(f"| {nmin}+ | {ex} | {len(x)} | {x.win.mean()*100:.0f}% | {'–' if ex == 'C' else f'{x.exp.mean():.0f}%'} | {x.risk.median():.2f}% | {(0.07 / x.risk.median())*100:.0f}% | {x.R.mean():+.2f}R | {x.pct.mean():+.3f}% | {tt(x.R):+.1f} | "
                     f"{x[x.oos == 0].R.mean():+.2f}R | {x[x.oos == 1].R.mean():+.2f}R ({x.oos.sum()}) | {x[x.d == 1].R.mean():+.2f}R | {x[x.d == -1].R.mean():+.2f}R | {x.bars.median():.0f} |")
    L.append(f"\nExit C from random candles (same direction and stop distance): {baseC:+.2f}R.")
    x = tr[(tr.run >= 10) & (tr.ex == "C")]
    if len(x) > 100:
        L.append("\nExit C, 10+ quiet candles, sliced:\n\n| Slice | Trades | Avg R | In-sample | Out-of-sample |\n|---|---|---|---|---|")
        q = x.box_atr.quantile([1 / 3, 2 / 3]).to_numpy()
        for nm, m_ in (("Tight box (narrowest third, in ATRs)", x.box_atr <= q[0]), ("Middle third", (x.box_atr > q[0]) & (x.box_atr <= q[1])), ("Wide box (widest third)", x.box_atr > q[1]),
                       ("Breakout candle body ≥ 1.5 ATR", x.brk_atr >= 1.5), ("Breakout candle body < 1 ATR", x.brk_atr < 1.0),
                       ("Close less than 25% of the box beyond its edge", x.ext < 0.25), ("Close more than 50% of the box beyond its edge", x.ext > 0.5)):
            y = x[m_]
            L.append(f"| {nm} | {len(y)} | {y.R.mean():+.2f}R | {y[y.oos == 0].R.mean():+.2f}R | {y[y.oos == 1].R.mean():+.2f}R |")
pd.concat(ALL).to_csv("results/kc_squeeze_trades.csv", index=False)
open("results/kc_squeeze_study.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
