"""
Trade WITH the extension of a finished 1h impulse leg (the opposite of pine/leg_extension_fade.pine).

After a finished leg of >= 5 % (leg up: bottom S -> top E; levels in leg lengths from S, so 1.0x = E, 2.0x = doubled):
    stop-order entry at ENTRY x (in the leg's direction), stop at STOP x, target at TARGET x.
    The setup is dropped if price trades back to 0x first, or after 500 bars. Trades of different legs may overlap.
Candle rules: a gap through the entry fills at the open; the target cannot be hit on the entry candle;
"pessimistic" = the stop can be hit on the entry candle, "optimistic" = it cannot. Stop before target in one candle.
Fees: Bybit VIP 3 futures (taker entry, maker target, taker stop) + funding. R = planned risk (entry level to stop).
Baseline: random entry times on the same coin with the same direction and the same stop / target distances in %,
which is what the coin's drift and volatility alone would give.
In-sample = first 70 % of the candles.

    python leg_breakout_study.py <data_dir>   -> results/leg_breakout_study.md
"""
import sys

import numpy as np
import pandas as pd

from impulse_study import find_legs

D = sys.argv[1]
MINPCT, HOR, WAIT = 5.0, 3000, 500
TAKER, MAKER, FUND = 0.035, 0.014, 0.01
ENT = (1.0, 1.1, 1.25, 1.5)
STP = (0.0, 0.5, 0.75, 1.0)
TGT = (1.5, 2.0, 2.5, 3.0)
rng = np.random.default_rng(7)
DATA = {}
for coin in ("btc", "eth"):
    df = pd.read_csv(f"{D}/{coin}_1h.csv", index_col=0, parse_dates=True)
    df = df[(df[["open", "high", "low", "close"]] > 0).all(axis=1)]
    o, h, l, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    legs = [(ci, sP, eP, d) for sB, eB, sP, eP, d, ci in find_legs(h, l, c) if abs(eP - sP) / sP * 100 >= MINPCT]
    DATA[coin] = dict(t=df.index, o=o, h=h, l=l, c=c, legs=legs, n=len(c))


def exit_sim(X, d, i, e, stp, tgt, pess):
    """Entry at bar i, price e (long-space arrays chosen by d). Returns (pct, win flag: 1 target, 0 stop, -1 time, hours)."""
    O, H, L, C = X[d]
    j1 = min(X["n"], i + HOR)
    lo, hi = L[i:j1], H[i:j1]
    s = lo <= stp
    if not pess:
        s = s.copy(); s[0] = False
    g = hi >= tgt
    g = g.copy(); g[0] = False
    si = int(np.argmax(s)) if s.any() else 10 ** 9
    gi = int(np.argmax(g)) if g.any() else 10 ** 9
    if si == gi == 10 ** 9:
        k, px, w = j1 - 1 - i, C[j1 - 1], -1
    elif si <= gi:
        k, px, w = si, (min(O[i + si], stp) if si > 0 else stp), 0
    else:
        k, px, w = gi, tgt, 1
    pct = (px - e) / abs(e) * 100 - TAKER - (MAKER if w == 1 else TAKER) - d * FUND * k / 8
    return pct, w, k


def prep(coin):
    x = DATA[coin]
    x[1] = (x["o"], x["h"], x["l"], x["c"])
    x[-1] = (-x["o"], -x["l"], -x["h"], -x["c"])
    return x


def run(coin, ent, stp, tgt, pess=True):
    X = prep(coin)
    rows = []
    for ci, sP, eP, d in X["legs"]:
        O, H, L, C = X[d]
        f = lambda v: d * (sP + v * (eP - sP))
        le, ls, lt, l0 = f(ent), f(stp), f(tgt), f(0.0)
        a, b = ci + 1, min(X["n"], ci + 1 + WAIT)
        hit = np.flatnonzero(H[a:b] >= le)
        if not len(hit):
            continue
        i = a + hit[0]
        if (L[a:i + 1] <= l0).any() or i >= X["n"] - 1:
            continue
        e = max(O[i], le)
        if e >= lt:
            continue
        pct, w, k = exit_sim(X, d, i, e, ls, lt, pess)
        risk = (le - ls) / abs(le) * 100
        rows.append(dict(coin=coin, i=i, time=X["t"][i], d=d, pct=pct, R=pct / risk, win=w, hours=k, risk=risk, sd=(e - ls) / abs(e), td=(lt - e) / abs(e)))
    return pd.DataFrame(rows)


def baseline(tr, mult=4):
    """Random entry times, same coin / direction / % distances."""
    out = []
    for coin, g in tr.groupby("coin"):
        X = prep(coin)
        for _ in range(mult):
            idx = rng.integers(200, X["n"] - 2, len(g))
            for i, (_, r) in zip(idx, g.iterrows()):
                e = X[r.d][3][i - 1]                                  # previous close, in long-space
                pct, w, k = exit_sim(X, r.d, i, e, e - r.sd * abs(e), e + r.td * abs(e), True)
                out.append((pct / r.risk, pct, r.d))
    b = pd.DataFrame(out, columns=["R", "pct", "d"])
    return b


def split(coin):
    return DATA[coin]["t"][int(DATA[coin]["n"] * 0.7)]


def summ(tr):
    if len(tr) < 5:
        return None
    isd = pd.concat([g[g.time < split(c)] for c, g in tr.groupby("coin")])
    ood = pd.concat([g[g.time >= split(c)] for c, g in tr.groupby("coin")])
    t = lambda v: v.mean() / v.std() * np.sqrt(len(v)) if len(v) > 5 and v.std() > 0 else np.nan
    return dict(n=len(tr), win=(tr.win == 1).mean() * 100, R=tr.R.mean(), pct=tr.pct.mean(), t=t(tr.R), isR=isd.R.mean(), ooR=ood.R.mean(), ist=t(isd.R), oot=t(ood.R), n_oo=len(ood), risk=tr.risk.median(), hours=tr.hours.median(), tot=tr.pct.sum())


def main():
    L = ["# Trading with the extension of a 1h impulse leg (python/leg_breakout_study.py)\n",
         f"BTC and ETH 1h (Coinbase), legs of ≥ {MINPCT:.0f}%. Entry / stop / target in leg lengths from the leg's start. R after Bybit VIP 3 fees and funding. In-sample = first 70% (to {split('btc').date()}).\n"]
    G = []
    for ent in ENT:
        for stp in STP:
            for tgt in TGT:
                if not (stp < ent < tgt):
                    continue
                both = pd.concat([run(c, ent, stp, tgt) for c in ("btc", "eth")])
                for nm, x in (("legs up → long", both[both.d == 1]), ("legs down → short", both[both.d == -1])):
                    for coin in ("btc", "eth", "both"):
                        y = x if coin == "both" else x[x.coin == coin]
                        s = summ(y)
                        if s:
                            G.append(dict(side=nm, coin=coin, ent=ent, stp=stp, tgt=tgt, **s))
    G = pd.DataFrame(G)
    G.to_csv("results/leg_breakout_grid.csv", index=False)
    hdr = "| Side | Coin | Entry | Stop | Target | Trades | Win | Median risk | Avg R | Avg % | t | In-sample R | Out-of-sample R (trades) | OOS t | Median hours |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"
    row = lambda r: (f"| {r.side} | {r.coin.upper()} | {r.ent}× | {r.stp}× | {r.tgt}× | {r.n} | {r.win:.0f}% | {r.risk:.1f}% | {r.R:+.2f}R | {r.pct:+.2f}% | {r.t:+.1f} | {r.isR:+.2f}R | {r.ooR:+.2f}R ({r.n_oo}) | {r.oot:+.1f} | {r.hours:.0f} |")
    for side in ("legs up → long", "legs down → short"):
        g = G[(G.side == side) & (G.coin == "both")]
        L.append(f"\n## {side}: {len(g)} combinations, {((g.isR > 0) & (g.ooR > 0)).sum()} positive in both halves, {((g.ist > 2) & (g.oot > 2)).sum()} with t > 2 in both, {((g.isR < 0) & (g.ooR < 0)).sum()} negative in both\n")
        L.append("Average R by entry and stop (target 2×, both coins):\n\n| Entry \\ Stop | " + " | ".join(f"{s}×" for s in STP) + " |\n|---|" + "---|" * len(STP))
        for ent in ENT:
            L.append(f"| {ent}× | " + " | ".join((lambda q: f"{q.R.iloc[0]:+.2f}R ({q.n.iloc[0]})" if len(q) else "–")(g[(g.ent == ent) & (g.stp == s) & (g.tgt == 2.0)]) for s in STP) + " |")
        g = g.assign(mt=g[["ist", "oot"]].min(axis=1)).sort_values("mt", ascending=False)
        L.append("\nTop 8 by the weaker half:\n\n" + hdr)
        L += [row(r) for _, r in g.head(8).iterrows()]

    L.append("\n## The pre-chosen version (exact mirror of the fade): entry 1.25×, stop 0×, target 2× — and tighter-stop variants\n\n" + hdr)
    picks = [(1.25, 0.0, 2.0), (1.25, 0.75, 2.0), (1.25, 1.0, 2.0), (1.0, 0.5, 2.0), (1.1, 0.75, 2.0)]
    for ent, stp, tgt in picks:
        for side in ("legs up → long", "legs down → short"):
            for coin in ("btc", "eth"):
                q = G[(G.side == side) & (G.coin == coin) & (G.ent == ent) & (G.stp == stp) & (G.tgt == tgt)]
                if len(q):
                    L.append(row(q.iloc[0]))
    L.append("\n## Checks on the long side (both coins)\n\n| Entry / stop / target | Avg R | Random-entry baseline R | Edge over baseline | Optimistic entry candle R | 2016–19 | 2020–22 | 2023–26 | Deepest drawdown (R) | Longest losing run |\n|---|---|---|---|---|---|---|---|---|---|")
    for ent, stp, tgt in picks:
        tr = pd.concat([run(c, ent, stp, tgt) for c in ("btc", "eth")])
        tr = tr[tr.d == 1].sort_values("time")
        op = pd.concat([run(c, ent, stp, tgt, False) for c in ("btc", "eth")])
        op = op[op.d == 1]
        b = baseline(tr)
        y = tr.time.dt.year
        eq = tr.R.cumsum()
        streak = max((sum(1 for _ in grp) for k, grp in __import__("itertools").groupby(tr.R < 0) if k), default=0)
        L.append(f"| {ent}× / {stp}× / {tgt}× | {tr.R.mean():+.2f}R | {b.R.mean():+.2f}R | {tr.R.mean() - b.R.mean():+.2f}R | {op.R.mean():+.2f}R | "
                 + " | ".join(f"{tr[(y >= a) & (y <= z)].R.mean():+.2f}R ({((y >= a) & (y <= z)).sum()})" for a, z in ((2016, 2019), (2020, 2022), (2023, 2026))) + f" | {(eq - eq.cummax()).min():.1f}R | {streak} |")
    open("results/leg_breakout_study.md", "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
