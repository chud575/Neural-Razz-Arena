"""
Daily "change of direction, then ride the streak".

Long:  the day closes UP after a DOWN day -> buy the close. Stop = that day's low. After every further day the stop
       moves to that day's low, so the trade ends the first time price trades below the previous day's low
       (a gap through the stop fills at the open). Shorts are the mirror image (down day after an up day, stop at the
       high, out when the previous day's high is traded above). Longs and shorts are tracked separately.
Fees: Bybit VIP 3 futures, taker in and out, funding 0.03 % per day (longs pay, shorts receive).
P&L in % of price; R = P&L / the entry risk (close to the day's low; floor 0.25 %).
Baselines: the same exit applied to an entry on EVERY day, and on every up (down) day.
In-sample = before 2023-09-01, out-of-sample after.

    python daily_flip_study.py <data_dir>   -> results/daily_flip_study.md
"""
import sys

import numpy as np
import pandas as pd

D = sys.argv[1]
COINS = ["btc", "eth", "sol", "xrp", "avax", "ltc", "link", "doge", "ada"]
TAKER, FUND_DAY = 0.035, 0.03
CUT = pd.Timestamp("2023-09-01")
rows = []
for coin in COINS:
    df = pd.read_csv(f"{D}/{coin}_1d.csv", index_col=0, parse_dates=True).iloc[:-1]      # drop the unfinished day
    df = df[(df[["open", "high", "low", "close"]] > 0).all(axis=1)]
    t = df.index
    gap = np.r_[False, (np.diff(t.values).astype("timedelta64[D]").astype(int) > 1)]
    seg = np.cumsum(gap)
    for d in (1, -1):
        o, h, l, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
        if d == -1:
            o, h, l, c = -o, -l, -h, -c
        v = df.volume.to_numpy(float)
        n = len(c)
        s = pd.Series(c)
        tr = np.maximum(h - l, np.maximum(abs(h - np.r_[c[0], c[:-1]]), abs(l - np.r_[c[0], c[:-1]])))
        atr = pd.Series(tr).rolling(14).mean().shift(1).to_numpy()
        ma20, ma50, ma200 = (s.rolling(k).mean().to_numpy() for k in (20, 50, 200))
        v20 = pd.Series(v).rolling(20).mean().shift(1).to_numpy()
        hh20 = pd.Series(h).rolling(20).max().shift(1).to_numpy()
        wk = pd.Series(o, index=t).groupby(t.to_period("W")).transform("first").to_numpy()   # the week's open
        up = c > o
        for i in range(201, n - 1):
            if seg[i] != seg[i - 201]:
                continue
            e, stop = c[i], l[i]
            risk = max((e - stop) / abs(e) * 100, 0.25)
            x, j = None, i + 1
            while j < n and seg[j] == seg[i]:
                if l[j] < stop:
                    x = min(o[j], stop)
                    break
                stop = l[j]
                j += 1
            if x is None:
                continue
            days = j - i
            pct = (x - e) / abs(e) * 100 - 2 * TAKER - d * FUND_DAY * days
            streak = 0
            while streak < 10 and not up[i - 1 - streak]:
                streak += 1
            rows.append(dict(coin=coin, time=t[i], d=d, pct=pct, R=pct / risk, days=days, risk=risk,
                             up=bool(up[i]), flip=bool(up[i] and not up[i - 1]),
                             body=(c[i] - o[i]) / atr[i] if atr[i] > 0 else np.nan, clv=(c[i] - l[i]) / (h[i] - l[i]) if h[i] > l[i] else 0.5,
                             engulf=bool(c[i] > o[i - 1]), above_prev_high=bool(c[i] > h[i - 1]), streak=streak,
                             t50=bool(c[i] > ma50[i]), t200=bool(c[i] > ma200[i]), t20=bool(c[i] > ma20[i]), cross=bool(ma50[i] > ma200[i]),
                             week=bool(c[i] > wk[i]), vol=v[i] / v20[i] if v20[i] > 0 else np.nan, new20=bool(c[i] > hh20[i]),
                             below20=bool(c[i] < ma20[i])))
T = pd.DataFrame(rows)
T.to_csv("results/daily_flip_trades.csv", index=False)
tt = lambda x: x.mean() / x.std() * np.sqrt(len(x)) if len(x) > 5 and x.std() > 0 else np.nan
L = ["# Daily change of direction, ride the streak (python/daily_flip_study.py)\n",
     f"Daily candles (Coinbase), {', '.join(c.upper() for c in COINS)}; {T.time.min().date()} → {T.time.max().date()}. Buy the close of an up day that follows a down day; stop at the day's low, trailed to each new day's low. "
     "Shorts mirrored. After Bybit VIP 3 fees and funding. In-sample before 2023-09.\n"]
HDR = "| Entries | Trades | Profitable | Avg days held | Median risk | Avg per trade | Avg R | t (R) | In-sample R | Out-of-sample R (trades) | BTC R (trades) | ETH R | Other coins R |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|"


def line(nm, x):
    if len(x) < 20:
        return f"| {nm} | {len(x)} | – | – | – | – | – | – | – | – | – | – | – |"
    b, e_, oth = x[x.coin == "btc"], x[x.coin == "eth"], x[~x.coin.isin(["btc", "eth"])]
    return (f"| {nm} | {len(x)} | {(x.pct > 0).mean()*100:.0f}% | {x.days.mean():.1f} | {x.risk.median():.1f}% | {x.pct.mean():+.2f}% | {x.R.mean():+.2f}R | {tt(x.R):+.1f} | {x[x.time < CUT].R.mean():+.2f}R | "
            f"{x[x.time >= CUT].R.mean():+.2f}R ({(x.time >= CUT).sum()}) | {b.R.mean():+.2f}R ({len(b)}) | {e_.R.mean():+.2f}R | {oth.R.mean():+.2f}R |")


for d, side in ((1, "Longs"), (-1, "Shorts")):
    A = T[T.d == d]
    F = A[A.flip]
    L.append(f"\n## {side}\n\n" + HDR)
    L.append(line("Baseline: enter every day", A))
    L.append(line("Baseline: every " + ("up" if d == 1 else "down") + " day", A[A.up]))
    L.append(line("**The idea: first " + ("up day after a down day" if d == 1 else "down day after an up day") + "**", F))
    L.append("\nOne filter at a time (on top of the idea):\n\n" + HDR)
    filt = [("Body ≥ 0.5 ATR", F.body >= 0.5), ("Body ≥ 1 ATR", F.body >= 1.0), ("Body < 0.5 ATR", F.body < 0.5),
            ("Closes in the top quarter of its range", F.clv >= 0.75), ("Engulfs: closes beyond the previous day's open", F.engulf),
            ("Closes beyond the previous day's high", F.above_prev_high), ("After 1 opposite day only", F.streak == 1), ("After 2+ opposite days", F.streak >= 2),
            ("After 3+ opposite days", F.streak >= 3), ("With the trend: beyond the 20-day average", F.t20), ("With the trend: beyond the 50-day average", F.t50),
            ("With the trend: beyond the 200-day average", F.t200), ("50-day average beyond the 200-day", F.cross), ("Against the trend: wrong side of the 50-day average", ~F.t50),
            ("Week is going the same way (close beyond the week's open)", F.week), ("Volume ≥ 1.5× its 20-day average", F.vol >= 1.5),
            ("Closes at a new 20-day extreme", F.new20), ("Risk ≤ 3%", F.risk <= 3), ("Risk > 5%", F.risk > 5)]
    for nm, m_ in filt:
        L.append(line(nm, F[m_]))
    L.append("\nCombinations:\n\n" + HDR)
    combos = [("Body ≥ 1 ATR + beyond the 50-day average", (F.body >= 1) & F.t50),
              ("Body ≥ 1 ATR + closes beyond the previous day's high", (F.body >= 1) & F.above_prev_high),
              ("Body ≥ 1 ATR + new 20-day extreme", (F.body >= 1) & F.new20),
              ("Closes beyond the previous day's high + beyond the 50-day average", F.above_prev_high & F.t50),
              ("Closes beyond the previous day's high + week same way + beyond the 50-day average", F.above_prev_high & F.week & F.t50),
              ("Body ≥ 0.5 ATR + top quarter + beyond the 50- and 200-day averages", (F.body >= 0.5) & (F.clv >= 0.75) & F.t50 & F.t200),
              ("Body ≥ 1 ATR + risk ≤ 5%", (F.body >= 1) & (F.risk <= 5))]
    for nm, m_ in combos:
        L.append(line(nm, F[m_]))
    # not requiring the flip: is the flip itself doing anything?
    L.append("\nSame filters WITHOUT requiring the change of direction (any " + ("up" if d == 1 else "down") + " day):\n\n" + HDR)
    U = A[A.up]
    L.append(line("Body ≥ 1 ATR", U[U.body >= 1]))
    L.append(line("Body ≥ 1 ATR + new 20-day extreme", U[(U.body >= 1) & U.new20]))
    L.append(line("Closes beyond the previous day's high + beyond the 50-day average", U[U.above_prev_high & U.t50]))
    yr = F.groupby(F.time.dt.year).R.agg(["size", "mean"])
    L.append("\nThe idea by year (all coins): " + "; ".join(f"{y}: {int(r['size'])} trades, {r['mean']:+.2f}R" for y, r in yr.iterrows()) + ".")
    big = F.sort_values("R", ascending=False)
    L.append(f"Share of the total R that comes from the best 5% of trades: {big.head(max(1, len(F)//20)).R.sum() / F.R.sum() * 100:.0f}% (total {F.R.sum():+.0f}R). Longest run of losing trades on BTC: "
             f"{max((sum(1 for _ in g) for k, g in __import__('itertools').groupby(F[F.coin == 'btc'].sort_values('time').pct < 0) if k), default=0)}.")
open("results/daily_flip_study.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
