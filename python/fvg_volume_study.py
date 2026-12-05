"""
Fair value gap left by a high-volume impulse candle: enter when price comes back into the gap.

Bearish gap (mirrored for bullish): three candles where candle 3's high is below candle 1's low and the middle
(impulse) candle closed down. Box = [candle 3 high, candle 1 low]; it must be at least 0.25 ATR(14) tall.
Normalised volume = volume / SMA(volume, 50) x 100 (the "Normalized Volume" script); the impulse candle's value is used.
Entry: limit SHORT at the bottom of the box the first time price trades back into it, within 48 candles
       (a gap open inside the box fills at the open; an open above the box is skipped).
Stop:  the top of the box (or the impulse candle's high - "wide stop").
Targets: 1R, 2R, 3R, or the lowest low made between the gap and the entry ("the low").
Candle rules: the stop can be hit on the entry candle, a target cannot; stop before target in one candle.
Trend: daily = yesterday's close against its 50-day average; also the candle's close against its own EMA 200.
Fees: Bybit VIP 3 futures (maker entry and target, taker stop) + funding. R = entry to stop.
In-sample = first 70 % of each file.

    python fvg_volume_study.py <data_dir>   -> results/fvg_volume_study.md
"""
import sys

import numpy as np
import pandas as pd

D = sys.argv[1]
TAKER, MAKER, FUND = 0.035, 0.014, 0.01
WAIT, HOR = 48, 2000


def load(coin, tf):
    if tf == "4h":
        df = pd.read_csv(f"{D}/{coin}_1h.csv", index_col=0, parse_dates=True)
        df = df.resample("4h").agg({"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}).dropna()
    else:
        df = pd.read_csv(f"{D}/{coin}_{tf}.csv", index_col=0, parse_dates=True)
    return df[(df[["open", "high", "low", "close"]] > 0).all(axis=1)]


def study(coin, tf):
    df = load(coin, tf)
    o_, h_, l_, c_, v = (df[k].to_numpy(float) for k in ("open", "high", "low", "close", "volume"))
    t, n = df.index, len(df)
    hpb = (t[1] - t[0]).total_seconds() / 3600
    nv = v / pd.Series(v).rolling(50).mean().to_numpy() * 100
    pc = np.r_[c_[0], c_[:-1]]
    atr = pd.Series(np.maximum(h_ - l_, np.maximum(abs(h_ - pc), abs(l_ - pc)))).ewm(alpha=1 / 14, adjust=False).mean().to_numpy()
    ema200 = pd.Series(c_).ewm(span=200, adjust=False).mean().to_numpy()
    dc = df.close.resample("1D").last().dropna()
    dtr = (dc < dc.rolling(50).mean()).astype(float).where(dc.rolling(50).mean().notna()).shift(1)     # 1 = daily downtrend, known at the day's open
    ddn = dtr.reindex(t.floor("1D")).to_numpy()
    cut = t[int(n * 0.7)]
    rows = []
    for d in (-1, 1):                                    # trade direction; work in a space where the trade is a SHORT
        o, h, l, c = (o_, h_, l_, c_) if d == -1 else (-o_, -l_, -h_, -c_)
        for i in range(210, n - 2):
            if not (h[i] < l[i - 2] and c[i - 1] < o[i - 1]):
                continue
            bot, top = h[i], l[i - 2]
            if top - bot < 0.25 * atr[i - 1]:
                continue
            hit = np.flatnonzero(h[i + 1:i + 1 + WAIT] >= bot)
            if not len(hit):
                rows.append(dict(coin=coin, tf=tf, time=t[i], d=d, filled=0, nv=nv[i - 1]))
                continue
            j = i + 1 + hit[0]
            if o[j] >= top:
                continue
            e = max(bot, o[j])
            low_before = l[i:j].min()
            dd = ddn[i]
            trend = "none" if dd != dd else ("with" if (dd == 1) == (d == -1) else "against")
            ema_tr = "with" if (c[i] < (ema200[i] if d == -1 else -ema200[i])) else "against"
            base = dict(coin=coin, tf=tf, time=t[j], d=d, filled=1, nv=nv[i - 1], nvmax=np.nanmax(nv[i - 2:i + 1]), body=(o[i - 1] - c[i - 1]) / atr[i - 2], gap_atr=(top - bot) / atr[i - 1],
                        wait=j - i, trend=trend, ema_tr=ema_tr, oos=int(t[j] >= cut), gap_pct=(top - bot) / abs(e) * 100)
            for stop_nm, stp in (("box", top), ("wide", max(h[i - 1], h[i - 2]))):
                risk = stp - e
                if risk <= 0:
                    continue
                tg = {"1R": e - risk, "2R": e - 2 * risk, "3R": e - 3 * risk}
                if e - low_before >= 0.5 * risk:
                    tg["low"] = low_before
                s = h[j:j + HOR] >= stp
                si = int(np.argmax(s)) if s.any() else 10 ** 9
                for nm, tp in tg.items():
                    g = l[j:j + HOR] <= tp
                    g = g.copy(); g[0] = False
                    gi = int(np.argmax(g)) if g.any() else 10 ** 9
                    if si == gi == 10 ** 9:
                        continue
                    win = gi < si
                    k = min(si, gi)
                    px = tp if win else (max(o[j + k], stp) if k > 0 else stp)
                    pct = (e - px) / abs(e) * 100 - MAKER - (MAKER if win else TAKER) - d * FUND * k * hpb / 8
                    rk = risk / abs(e) * 100
                    rows.append(dict(base, stop=stop_nm, tgt=nm, pct=pct, R=pct / rk, win=int(win), risk=rk, bars=k, exp=risk / (risk + (e - tp)) * 100))
    return pd.DataFrame(rows)


tt = lambda v: v.mean() / v.std() * np.sqrt(len(v)) if len(v) > 5 and v.std() > 0 else np.nan
SETS = [("btc", "1h"), ("eth", "1h"), ("btc", "15m"), ("btc", "4h"), ("eth", "4h")]
T = pd.concat([study(c, tf) for c, tf in SETS])
T.to_csv("results/fvg_volume_trades.csv", index=False)
L = ["# Fair value gap after a high-volume impulse candle (python/fvg_volume_study.py)\n",
     "Limit entry at the near edge of the gap when price returns to it (within 48 candles), stop at the far edge. R after Bybit VIP 3 fees. 'Predicted' = the win rate the stop and target distances alone give.\n"]
HDR = "| Filter | Trades | Win | Predicted | Median risk | Avg R | t | In-sample R | Out-of-sample R (trades) |\n|---|---|---|---|---|---|---|---|---|"


def line(nm, x):
    if len(x) < 15:
        return f"| {nm} | {len(x)} | – | – | – | – | – | – | – |"
    return (f"| {nm} | {len(x)} | {x.win.mean()*100:.0f}% | {x.exp.mean():.0f}% | {x.risk.median():.2f}% | {x.R.mean():+.2f}R | {tt(x.R):+.1f} | {x[x.oos == 0].R.mean():+.2f}R | {x[x.oos == 1].R.mean():+.2f}R ({x.oos.sum()}) |")


for coin, tf in SETS:
    A = T[(T.coin == coin) & (T.tf == tf)]
    for d, side in ((-1, "Shorts (bearish gaps)"), (1, "Longs (bullish gaps)")):
        X = A[A.d == d]
        F = X[X.filled == 1]
        allg = X.drop_duplicates(["time", "filled"]) if False else None
        n_gaps = len(X[X.filled == 0]) + F.drop_duplicates("time").shape[0]
        L.append(f"\n## {coin.upper()} {tf} — {side}: {n_gaps} gaps, {F.drop_duplicates('time').shape[0] / max(n_gaps, 1) * 100:.0f}% revisited within 48 candles ({F.time.min().date()} → {F.time.max().date()})\n")
        B = F[(F.stop == "box") & (F.tgt == "2R")]
        L.append("Stop at the far edge of the box, target 2R:\n\n" + HDR)
        for nm, m in (("All gaps", B.nv > -1), ("Impulse volume ≥ 150", B.nv >= 150), ("Impulse volume ≥ 250", B.nv >= 250), ("Impulse volume < 150", B.nv < 150),
                      ("Impulse body ≥ 2 ATR", B.body >= 2), ("Volume ≥ 150 and body ≥ 2 ATR", (B.nv >= 150) & (B.body >= 2)),
                      ("With the daily trend", B.trend == "with"), ("Against the daily trend", B.trend == "against"),
                      ("Volume ≥ 150, with the daily trend", (B.nv >= 150) & (B.trend == "with")), ("Volume ≥ 150, against the daily trend", (B.nv >= 150) & (B.trend == "against")),
                      ("Volume ≥ 150, right side of the EMA 200", (B.nv >= 150) & (B.ema_tr == "with")),
                      ("Volume ≥ 150, revisited within 6 candles", (B.nv >= 150) & (B.wait <= 6)), ("Volume ≥ 150, revisited after 6+ candles", (B.nv >= 150) & (B.wait > 6))):
            L.append(line(nm, B[m]))
        V = F[F.nv >= 150]
        L.append("\nImpulse volume ≥ 150, by exit:\n\n" + HDR.replace("Filter", "Stop / target"))
        for stop in ("box", "wide"):
            for tg in ("1R", "2R", "3R", "low"):
                L.append(line(f"{'far edge of the box' if stop == 'box' else 'impulse candle extreme'} / {tg if tg != 'low' else 'the low before the pullback'}", V[(V.stop == stop) & (V.tgt == tg)]))
open("results/fvg_volume_study.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
