"""
Impulse legs of 5 % or more on the 1-hour chart: where was the last pivot, and what came first afterwards —
price back through the start of the leg, or the leg "doubled" (another full leg length beyond its extreme)?

Legs = pine/impulse_legs.pine defaults (impulse_study.find_legs). Leg up: bottom S -> top E; legs down are mirrored
("below" means "on the wrong side of the leg start"). Pivots = swing length 5 (Trend Finder default), confirmed
before the leg started.
Race: starts the bar after the leg's extreme. "Failed" = a low at or below S. "Doubled" = a high at or above E + (E - S).
A candle that does both counts as failed.
Trade check: enter at the close of the candle that confirms the leg has ended (the first moment the leg is known),
stop at S, target the double. Fees: Bybit VIP 3 futures + funding.

    python leg_5pct_study.py <data_dir>   -> results/leg_5pct_study.md, results/leg_5pct_last50_<coin>.csv
"""
import sys

import numpy as np
import pandas as pd

import run_btc_sweep as S
from dtdb_backtest import pivots
from impulse_study import find_legs

D = sys.argv[1]
MINPCT, PL, LAST = 5.0, 5, 50
L = ["# 1h impulse legs of 5 % or more — pivots, and fail-or-double (python/leg_5pct_study.py)\n"]


def study(coin):
    df = pd.read_csv(f"{D}/{coin}_1h.csv", index_col=0, parse_dates=True)
    df = df[(df[["open", "high", "low", "close"]] > 0).all(axis=1)]
    o, h, l, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    t, n = df.index, len(df)
    ph, pl = pivots(h, l, PL)                       # indexed by confirmation bar (pivot bar = index - PL)
    rows = []
    for sB, eB, sP, eP, d, ci in find_legs(h, l, c):
        size = abs(eP - sP)
        pct = size / sP * 100
        if pct < MINPCT:
            continue
        r = dict(coin=coin, start=t[sB], dir="up" if d == 1 else "down", start_px=sP, end_px=eP, pct=pct, bars=eB - sB, confirm=t[ci])
        # ── pivots before the leg (confirmed by the leg's first bar)
        pv = pl if d == 1 else ph
        conf = np.flatnonzero(~np.isnan(pv[:sB + 1]))
        r["start_is_pivot"] = int(sB + PL < n and not np.isnan(pv[sB + PL]))
        if len(conf):
            k = conf[-1]
            r["last_piv_gap"] = d * (sP - pv[k]) / sP * 100          # + = pivot is beyond the leg start (below a leg up)
            r["last_piv_bars"] = sB - (k - PL)
            bey = [k for k in conf[::-1][:400] if d * (sP - pv[k]) > 0]
            if bey:
                k = bey[0]
                r["bey_gap"] = d * (sP - pv[k]) / sP * 100
                r["bey_gap_leg"] = d * (sP - pv[k]) / size
                r["bey_bars"] = sB - (k - PL)
        # ── race from the extreme
        tgt = eP + d * size
        hh, ll = (h, l) if d == 1 else (-l, -h)
        S_, E_, T_ = (sP, eP, tgt) if d == 1 else (-sP, -eP, -tgt)
        f = np.flatnonzero(ll[eB + 1:] <= S_)
        g = np.flatnonzero(hh[eB + 1:] >= T_)
        fi = f[0] if len(f) else 10 ** 9
        gi = g[0] if len(g) else 10 ** 9
        if fi == gi == 10 ** 9:
            r["res"] = "open"
        else:
            r["res"] = "failed" if fi <= gi else "doubled"
            k = min(fi, gi)
            r["hours"] = k + 1
            seg = slice(eB + 1, eB + 2 + k)
            r["max_ext"] = (hh[seg].max() - E_) / size               # furthest beyond the extreme, in leg lengths (can be < 0)
            r["max_pull"] = (E_ - ll[seg].min()) / size              # deepest pullback, share of the leg
            if r["res"] == "doubled":
                r["pull_before_double"] = (E_ - ll[eB + 1:eB + 2 + k].min()) / size
            for x in (0.25, 0.5):
                gx = np.flatnonzero(hh[eB + 1:] >= E_ + x * size)
                r[f"ext{x}"] = int(len(gx) and gx[0] < fi)
            nh = np.flatnonzero(hh[eB + 1:] > E_)
            r["new_ext"] = int(len(nh) and nh[0] < fi)
        # ── trade at the confirmation close
        e = c[ci]
        if d * (e - sP) > 0 and d * (tgt - e) > 0 and ci + 1 < n:
            E2 = e * d
            f = np.flatnonzero(ll[ci + 1:] <= S_)
            g = np.flatnonzero(hh[ci + 1:] >= T_)
            fi = f[0] if len(f) else 10 ** 9
            gi = g[0] if len(g) else 10 ** 9
            if min(fi, gi) < 10 ** 9:
                win = gi < fi
                k = min(fi, gi)
                risk, rew = (E2 - S_) / e, (T_ - E2) / e
                if not win and ci + 1 + k < n:                       # a gap through the stop fills at the open
                    risk = max(risk, d * (e - o[ci + 1 + k]) / e)
                cost = S.cost_fraction(d, win, k + 1)
                r.update(tr_win=int(win), tr_pct=((rew if win else -risk) - cost) * 100, tr_R=((rew if win else -risk) - cost) / ((E2 - S_) / e),
                         tr_exp=(E2 - S_) / (T_ - S_) * 100, tr_rr=rew / ((E2 - S_) / e), tr_risk=(E2 - S_) / e * 100)
        rows.append(r)
    return pd.DataFrame(rows)


def med(x):
    return np.nan if len(x.dropna()) == 0 else x.median()


def report(a, title):
    L.append(f"\n### {title}\n")
    L.append("| | Legs | Avg leg size | Leg start is itself a pivot | Last pivot was beyond the start | …by (median) | Nearest pivot beyond the start: median distance | …as share of the leg | Middle half of cases | …bars before the leg |\n|---|---|---|---|---|---|---|---|---|---|")
    for nm, x in (("All", a), ("Legs up (pivot below)", a[a.dir == "up"]), ("Legs down (pivot above)", a[a.dir == "down"])):
        if len(x) == 0:
            continue
        lp = x.last_piv_gap
        L.append(f"| {nm} | {len(x)} | {x.pct.mean():.1f}% | {x.start_is_pivot.mean()*100:.0f}% | {(lp > 0).mean()*100:.0f}% | {med(lp[lp > 0]):.2f}% | {med(x.bey_gap):.2f}% | {med(x.bey_gap_leg)*100:.0f}% | "
                 f"{x.bey_gap.quantile(.25):.2f}% – {x.bey_gap.quantile(.75):.2f}% | {med(x.bey_bars):.0f} |")
    L.append("\n| | Resolved | Doubled first | Failed first | Hours to resolve (avg / median) | …when doubled | …when failed | New extreme before failing | Reached 1.25× | Reached 1.5× | Deepest pullback before a double (median) | Doubled without pulling back 50% |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    for nm, x in (("All", a), ("Legs up", a[a.dir == "up"]), ("Legs down", a[a.dir == "down"])):
        x = x[x.res != "open"]
        if len(x) == 0:
            continue
        dbl, fl = x[x.res == "doubled"], x[x.res == "failed"]
        L.append(f"| {nm} | {len(x)} | {len(dbl)/len(x)*100:.0f}% | {len(fl)/len(x)*100:.0f}% | {x.hours.mean():.0f} / {x.hours.median():.0f} | {dbl.hours.mean():.0f} / {med(dbl.hours):.0f} | {fl.hours.mean():.0f} / {med(fl.hours):.0f} | "
                 f"{x.new_ext.mean()*100:.0f}% | {x['ext0.25'].mean()*100:.0f}% | {x['ext0.5'].mean()*100:.0f}% | {med(dbl.pull_before_double)*100:.0f}% | {(dbl.pull_before_double < 0.5).mean()*100 if len(dbl) else 0:.0f}% of doubles |")
    tr = a.dropna(subset=["tr_win"]) if "tr_win" in a else a.iloc[:0]
    if len(tr):
        L.append(f"\nTrade at the confirmation close (stop at the leg start, target the double): {len(tr)} trades, typical risk {tr.tr_risk.median():.1f}%, typical reward:risk {tr.tr_rr.median():.1f}:1, "
                 f"won {tr.tr_win.mean()*100:.0f}% (the distances alone predict {tr.tr_exp.mean():.0f}%), average {tr.tr_R.mean():+.2f}R = {tr.tr_pct.mean():+.2f}% per trade after fees, total {tr.tr_pct.sum():+.0f}%.")


for coin in ("btc", "eth"):
    a = study(coin)
    L.append(f"\n## {coin.upper()} — {len(a)} legs of ≥ {MINPCT:.0f}% since {a.start.min().date()}")
    last = a[a.res != "open"].tail(LAST)
    report(last, f"Last {len(last)} resolved legs ({last.start.min().date()} → {last.start.max().date()})")
    report(a, "All legs (for comparison)")
    for y0, y1 in ((2016, 2019), (2020, 2022), (2023, 2026)):
        x = a[(a.start.dt.year >= y0) & (a.start.dt.year <= y1) & (a.res != "open")]
        if len(x):
            L.append(f"- {y0}–{y1}: {len(x)} legs, doubled first {(x.res == 'doubled').mean()*100:.0f}%, median hours {x.hours.median():.0f}.")
    opn = a[a.res == "open"]
    if len(opn):
        L.append(f"- Still unresolved: {len(opn)} ({', '.join(str(s.date()) + ' ' + d for s, d in zip(opn.start, opn.dir))}).")
    sz = a[a.res != "open"]
    L.append("\nBy leg size (all history): " + "; ".join(f"{lo}–{hi if hi < 99 else '+'}%: {len(x)} legs, doubled {(x.res == 'doubled').mean()*100:.0f}%"
                                                         for lo, hi in ((5, 7), (7, 10), (10, 99)) for x in [sz[(sz.pct >= lo) & (sz.pct < hi)]] if len(x)))
    cols = ["start", "dir", "start_px", "end_px", "pct", "bars", "last_piv_gap", "bey_gap", "bey_bars", "res", "hours", "max_pull", "max_ext", "tr_R"]
    last[cols].round(3).to_csv(f"results/leg_5pct_last50_{coin}.csv", index=False)
open("results/leg_5pct_study.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
