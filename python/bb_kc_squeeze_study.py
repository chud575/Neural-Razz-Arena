"""
A "proper" squeeze: Bollinger Bands inside the Keltner Channel, then a breakout.

Squeeze (the usual TTM / LazyBear definition): Bollinger Bands (SMA 20 +/- 2 st.dev.) entirely inside the Keltner
Channel (SMA 20 +/- 1.5 x average true range 20). Box = the highest high and lowest low of the squeeze candles.
Entries (one per squeeze, after N or more squeeze candles):
    V1  first CLOSE outside the box, while the squeeze is on or within 3 candles after it ends -> that direction
    V2  V1, and the close must also be outside the wide channel of the earlier test (EMA 20 +/- 2 x ATR 10)
    V3  the candle the squeeze ends ("fires") -> direction of the squeeze momentum histogram
Exits:  A  stop at the middle of the box, target 2 x the risk
        C  stop at the middle of the box, then ride until the first close back across the EMA 20
Fees: Bybit VIP 3 futures + funding. R = entry risk. Baseline = exit C from random candles (same direction and stop %).
In-sample = first 70 % of each file.

    python bb_kc_squeeze_study.py <data_dir> btc_1m btc_1h ...   -> results/bb_kc_squeeze_study.md
"""
import sys

import numpy as np
import pandas as pd

D, FILES = sys.argv[1], sys.argv[2:]
TAKER, MAKER, FUND, HOR = 0.035, 0.014, 0.01, 3000
rng = np.random.default_rng(5)


def linreg_end(y, n=20):
    x = np.arange(n)
    sx, sxx = x.sum(), (x * x).sum()
    yy = np.nan_to_num(y)
    sy = np.convolve(yy, np.ones(n), "valid")
    sxy = np.convolve(yy, x[::-1], "valid")
    slope = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    out = np.full(len(y), np.nan)
    out[n - 1:] = sy / n + slope * ((n - 1) - sx / n)
    return out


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
    s = pd.Series(c)
    sma, sd = s.rolling(20).mean().to_numpy(), s.rolling(20).std(ddof=0).to_numpy()
    pc = np.r_[c[0], c[:-1]]
    tr = np.maximum(h - l, np.maximum(abs(h - pc), abs(l - pc)))
    rma = pd.Series(tr).rolling(20).mean().to_numpy()
    sq = (sma + 2 * sd < sma + 1.5 * rma) & (sma - 2 * sd > sma - 1.5 * rma)
    mid = (pd.Series(h).rolling(20).max().to_numpy() + pd.Series(l).rolling(20).min().to_numpy()) / 2
    mom = linreg_end(c - (mid + sma) / 2)
    ema = s.ewm(span=20, adjust=False).mean().to_numpy()
    atr10 = pd.Series(tr).ewm(alpha=1 / 10, adjust=False).mean().to_numpy()
    kU, kL = ema + 2 * atr10, ema - 2 * atr10
    cut = t[int(n * 0.7)]
    rows = []
    run, bh, bl, since_off, done = 0, np.nan, np.nan, 99, {"V1": True, "V2": True, "V3": True}
    last_run = 0

    def take(v, i, d, r_):
        e, m = c[i], (bh + bl) / 2
        risk = d * (e - m)
        if risk <= 0 or i >= n - 2:
            return
        rk = risk / e * 100
        for ex, res in (("A", exit_fixed(o, h, l, c, i, d, e, m, e + d * 2 * risk, hpb)), ("C", exit_ride(o, h, l, c, ema, i, d, e, m, hpb))):
            if res:
                rows.append(dict(file=name, time=t[i], v=v, ex=ex, d=d, run=r_, pct=res[0], R=res[0] / rk, win=res[1], bars=res[2], risk=rk, oos=int(t[i] >= cut)))

    for i in range(60, n):
        live = (sq[i] and run >= 1) or since_off <= 3
        r_ = run if sq[i - 1] else last_run
        if r_ >= 5 and (sq[i - 1] or since_off <= 3) and bh == bh:
            d = 1 if c[i] > bh else -1 if c[i] < bl else 0
            if d and not done["V1"]:
                done["V1"] = True
                take("V1", i, d, r_)
            if d and not done["V2"] and ((c[i] > kU[i]) if d == 1 else (c[i] < kL[i])):
                done["V2"] = True
                take("V2", i, d, r_)
            if not sq[i] and sq[i - 1] and not done["V3"] and mom[i] == mom[i] and mom[i] != 0:
                done["V3"] = True
                take("V3", i, 1 if mom[i] > 0 else -1, r_)
        if sq[i]:
            if run == 0:
                bh, bl = h[i], l[i]
                done = {"V1": False, "V2": False, "V3": False}
            else:
                bh, bl = max(bh, h[i]), min(bl, l[i])
            run += 1
            since_off = 0
        else:
            if run > 0:
                last_run, since_off = run, 0
            run = 0
            since_off += 1
    T = pd.DataFrame(rows)
    b = []
    x = T[(T.ex == "C") & (T.v == "V1")]
    for _ in range(2):
        for i, r in zip(rng.integers(60, n - HOR - 2, len(x)), x.itertuples()):
            res = exit_ride(o, h, l, c, ema, i, r.d, c[i], c[i] * (1 - r.d * r.risk / 100), hpb)
            if res:
                b.append(res[0] / r.risk)
    return T, (np.mean(b) if b else np.nan), sq.mean() * 100


tt = lambda v: v.mean() / v.std() * np.sqrt(len(v)) if len(v) > 5 and v.std() > 0 else np.nan
L = ["# Bollinger-inside-Keltner squeeze, then a breakout (python/bb_kc_squeeze_study.py)\n",
     "Squeeze = Bollinger (20, 2) inside Keltner (SMA 20 ± 1.5 × ATR 20). V1 = first close outside the squeeze box; V2 = V1 and outside EMA 20 ± 2 × ATR 10; V3 = the squeeze fires, direction from the momentum histogram. "
     "Exit A = stop at the box middle, 2:1 target; exit C = same stop, ride until a close back across the EMA 20. R after Bybit VIP 3 fees.\n"]
for name in FILES:
    T, base, share = study(name)
    L.append(f"\n## {name.replace('_', ' ').upper()} ({T.time.min().date()} → {T.time.max().date()}) — in a squeeze {share:.0f}% of the time; exit C from random candles {base:+.2f}R\n")
    L.append("| Entry | Squeeze candles | Exit | Trades | Win | Median risk | Avg R | Avg % | t | In-sample R | Out-of-sample R (trades) | Longs R | Shorts R |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for v in ("V1", "V2", "V3"):
        for nmin in (5, 10, 20):
            for ex in "AC":
                x = T[(T.v == v) & (T.run >= nmin) & (T.ex == ex)]
                if len(x) < 20:
                    continue
                L.append(f"| {v} | {nmin}+ | {ex} | {len(x)} | {x.win.mean()*100:.0f}% | {x.risk.median():.2f}% | {x.R.mean():+.2f}R | {x.pct.mean():+.3f}% | {tt(x.R):+.1f} | {x[x.oos == 0].R.mean():+.2f}R | "
                         f"{x[x.oos == 1].R.mean():+.2f}R ({x.oos.sum()}) | {x[x.d == 1].R.mean():+.2f}R | {x[x.d == -1].R.mean():+.2f}R |")
open("results/bb_kc_squeeze_study.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
