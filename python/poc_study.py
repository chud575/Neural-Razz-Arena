"""
Point of control (POC) and value area, from the previous UTC day's volume profile. BTC and ETH, 15m candles, 2020 ->.

Profile: each 15m candle's volume is spread evenly over its high-low range in bins of 0.1 % of price.
POC = the price bin with the most volume. Value area = the bins around the POC holding 70 % of the day's volume
(VAH = its top, VAL = its bottom).

A  Magnet: how often does today trade at yesterday's POC, compared with the MIRROR level (same distance from
   today's open, other side)? And how long until a POC is revisited at all?
B  Bounce: first touch of yesterday's POC today -> limit entry back toward the side price came from; stop and target
   a quarter of yesterday's range (1:1) or target twice that (1:2); out at 24:00 UTC otherwise. Same trade at the
   mirror level as the control. Entry candle: the stop can be hit, the target cannot.
C  "80 % rule": today opens outside yesterday's value area, then two consecutive 30-minute closes back inside ->
   enter toward the opposite edge of the value area; stop a quarter of the value-area width beyond the entry edge.
D  Open location: does opening above / below yesterday's POC or value area say anything about today's direction?
Fees: Bybit VIP 3 futures. In-sample = first 70 % of days.

    python poc_study.py <data_dir>   -> results/poc_study.md
"""
import sys

import numpy as np
import pandas as pd

D = sys.argv[1]
TAKER, MAKER = 0.035, 0.014
L = ["# Point of control and value area — previous day's volume profile (python/poc_study.py)\n",
     "BTC and ETH, 15m candles with volume (Coinbase spot), UTC days. P&L in % of price after Bybit VIP 3 fees.\n"]
A_rows, B_rows, C_rows, D_rows, N_rows = [], [], [], [], []


def profile(h, l, v, w):
    lo = int(np.floor(l.min() / w))
    n = int(np.floor(h.max() / w)) - lo + 1
    vol = np.zeros(n)
    a = np.floor(l / w).astype(int) - lo
    b = np.floor(h / w).astype(int) - lo
    for x, y, q in zip(a, b, v):
        vol[x:y + 1] += q / (y - x + 1)
    p = int(np.argmax(vol))
    i = j = p
    tot, acc = vol.sum(), vol[p]
    while acc < 0.7 * tot and (i > 0 or j < n - 1):
        up = vol[j + 1] if j < n - 1 else -1
        dn = vol[i - 1] if i > 0 else -1
        if up >= dn:
            j += 1; acc += up
        else:
            i -= 1; acc += dn
    return (lo + p + 0.5) * w, (lo + j + 1) * w, (lo + i) * w            # POC, VAH, VAL


def trade(o, h, l, c, i, e, d, stp, tgt, fee_in, first_full=False):
    """From bar i (entry at e, direction d). Returns (pct, outcome)."""
    for k in range(i, len(c)):
        if (l[k] <= stp) if d == 1 else (h[k] >= stp):
            px = stp if k == i else ((min(o[k], stp)) if d == 1 else max(o[k], stp))
            return d * (px - e) / e * 100 - fee_in - TAKER, "stop"
        if (k > i or first_full) and ((h[k] >= tgt) if d == 1 else (l[k] <= tgt)):
            return d * (tgt - e) / e * 100 - fee_in - MAKER, "target"
    return d * (c[-1] - e) / e * 100 - fee_in - TAKER, "close"


for coin in ("btc", "eth"):
    m = pd.read_csv(f"{D}/{coin}_15m.csv", index_col=0, parse_dates=True)
    m = m[(m[["open", "high", "low", "close"]] > 0).all(axis=1)]
    days = [(t, g) for t, g in m.groupby(m.index.floor("1D")) if len(g) >= 92]
    prof = {}
    for t, g in days:
        h, l, v = (g[k].to_numpy(float) for k in ("high", "low", "volume"))
        prof[t] = profile(h, l, v, g.open.iloc[0] * 0.001) + (h.max(), l.min(), g.close.iloc[-1])
    dl = [t for t, _ in days]
    hi_s = pd.Series({t: prof[t][3] for t in dl})
    lo_s = pd.Series({t: prof[t][4] for t in dl})
    for n_, (t, g) in enumerate(days):
        # naked POC: days until it is traded again, and the same for the mirror of that POC about that day's close
        poc, cl = prof[t][0], prof[t][5]
        mir = 2 * cl - poc
        fut_h, fut_l = hi_s.iloc[n_ + 1:n_ + 31].to_numpy(), lo_s.iloc[n_ + 1:n_ + 31].to_numpy()
        if len(fut_h) == 30:
            f = lambda x: next((k + 1 for k in range(30) if fut_l[k] <= x <= fut_h[k]), 99)
            N_rows.append(dict(coin=coin, poc=f(poc), mir=f(mir), dist=abs(cl - poc) / cl * 100))
        y = t - pd.Timedelta(days=1)
        if y not in prof:
            continue
        poc, vah, val, yh, yl, _ = prof[y]
        o, h, l, c = (g[k].to_numpy(float) for k in ("open", "high", "low", "close"))
        O, R = o[0], yh - yl
        ret = (c[-1] / O - 1) * 100
        loc = "above VAH" if O > vah else "below VAL" if O < val else "inside, above POC" if O > poc else "inside, below POC"
        D_rows.append(dict(coin=coin, day=t, loc=loc, ret=ret, up=int(ret > 0)))
        mirr = 2 * O - poc
        dist = abs(O - poc) / R
        A_rows.append(dict(coin=coin, day=t, dist=dist, poc=int(l.min() <= poc <= h.max()), mir=int(l.min() <= mirr <= h.max())))
        # B: first touch, bounce trade (and the mirror control)
        if dist > 0.02:
            for nm, lvl in (("POC", poc), ("mirror", mirr)):
                d = 1 if O > lvl else -1                                  # price comes down to it -> long; up to it -> short
                hit = np.flatnonzero((l <= lvl) if d == 1 else (h >= lvl))
                if not len(hit) or hit[0] >= len(c) - 1:
                    continue
                i = hit[0]
                for rr in (1, 2):
                    pct, oc = trade(o, h, l, c, i, lvl, d, lvl - d * 0.25 * R, lvl + d * rr * 0.25 * R, MAKER)
                    B_rows.append(dict(coin=coin, day=t, lvl=nm, rr=rr, pct=pct, oc=oc, d=d, hour=g.index[i].hour, dist=dist, risk=0.25 * R / lvl * 100))
        # C: the 80 % rule
        if O > vah or O < val:
            d = -1 if O > vah else 1                                      # travel direction once back inside
            inside = (c < vah) & (c > val)
            w = vah - val
            for k in range(3, len(c) - 1, 2):                             # k odd = a 30-minute close
                if inside[k] and inside[k - 2] and w > 0:
                    e = c[k]
                    tgt = val if d == -1 else vah
                    stp = (vah + 0.25 * w) if d == -1 else (val - 0.25 * w)
                    if d * (tgt - e) <= 0:
                        break
                    pct, oc = trade(o, h, l, c, k + 1, e, d, stp, tgt, TAKER, True)
                    reach = bool(((l[k + 1:] <= tgt) if d == -1 else (h[k + 1:] >= tgt)).any())
                    C_rows.append(dict(coin=coin, day=t, pct=pct, oc=oc, d=d, reach=int(reach), exp=abs(stp - e) / abs(stp - tgt) * 100, risk=abs(stp - e) / e * 100, hour=g.index[k].hour))
                    break

A, Bt, C, Dd, N = (pd.DataFrame(x) for x in (A_rows, B_rows, C_rows, D_rows, N_rows))
cut = A.day.sort_values().iloc[int(len(A) * 0.7)]
t_ = lambda v: v.mean() / v.std() * np.sqrt(len(v)) if len(v) > 5 and v.std() > 0 else np.nan

L.append(f"## A. Is yesterday's POC a magnet? ({len(A)} days)\n\n| Open is this far from the POC (× yesterday's range) | Days | Traded at the POC today | Traded at the mirror level | Difference |\n|---|---|---|---|---|")
for lo, hi in ((0, 0.1), (0.1, 0.25), (0.25, 0.5), (0.5, 1), (1, 99), (0, 99)):
    x = A[(A.dist >= lo) & (A.dist < hi)]
    L.append(f"| {'all' if hi == 99 and lo == 0 else f'{lo}–{hi}' if hi < 99 else f'over {lo}'} | {len(x)} | {x.poc.mean()*100:.0f}% | {x.mir.mean()*100:.0f}% | {(x.poc.mean() - x.mir.mean())*100:+.0f} pts |")
L.append(f"\nRevisit of a day's POC on later days (mirror = same distance on the other side of that day's close): next day {(N.poc <= 1).mean()*100:.0f}% vs {(N.mir <= 1).mean()*100:.0f}%; within 3 days {(N.poc <= 3).mean()*100:.0f}% vs {(N.mir <= 3).mean()*100:.0f}%; "
         f"within 7 days {(N.poc <= 7).mean()*100:.0f}% vs {(N.mir <= 7).mean()*100:.0f}%; within 30 days {(N.poc <= 30).mean()*100:.0f}% vs {(N.mir <= 30).mean()*100:.0f}%.")

L.append("\n## B. Bounce at the first touch of yesterday's POC\n\n| Level | Reward:risk | Trades | Target | Stop | Out at close | Avg per trade | t | In-sample | Out-of-sample | BTC | ETH | Median risk |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for rr in (1, 2):
    for nm in ("POC", "mirror"):
        x = Bt[(Bt.lvl == nm) & (Bt.rr == rr)]
        oc = x.oc.value_counts(normalize=True) * 100
        L.append(f"| {nm} | {rr}:1 | {len(x)} | {oc.get('target', 0):.0f}% | {oc.get('stop', 0):.0f}% | {oc.get('close', 0):.0f}% | {x.pct.mean():+.3f}% | {t_(x.pct):+.1f} | {x[x.day < cut].pct.mean():+.3f}% | {x[x.day >= cut].pct.mean():+.3f}% | "
                 f"{x[x.coin == 'btc'].pct.mean():+.3f}% | {x[x.coin == 'eth'].pct.mean():+.3f}% | {x.risk.median():.2f}% |")
x = Bt[(Bt.lvl == "POC") & (Bt.rr == 1)]
L.append("\nPOC bounce 1:1 by how far the open was from the POC: " + "; ".join(f"{lo}–{hi if hi < 99 else '+'}× range: {len(q)} trades, {q.pct.mean():+.3f}%" for lo, hi in ((0.02, 0.1), (0.1, 0.25), (0.25, 0.5), (0.5, 99)) for q in [x[(x.dist >= lo) & (x.dist < hi)]]) + ".")
L.append("By side: " + "; ".join(f"{nm}: {len(q)} trades, {q.pct.mean():+.3f}%" for nm, q in (("price falls to the POC (long)", x[x.d == 1]), ("price rises to the POC (short)", x[x.d == -1]))) + ".")

L.append(f"\n## C. The \"80 % rule\" (open outside the value area, then back inside)\n\n| | Trades | Reached the opposite edge the same day | Target before stop | Stopped | Out at close | Distances alone predict | Avg per trade | t | In-sample | Out-of-sample | Median risk |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
for nm, x in (("All", C), ("Opened above (short)", C[C.d == -1]), ("Opened below (long)", C[C.d == 1]), ("BTC", C[C.coin == "btc"]), ("ETH", C[C.coin == "eth"]), ("Back inside before 08:00 UTC", C[C.hour < 8])):
    oc = x.oc.value_counts(normalize=True) * 100
    L.append(f"| {nm} | {len(x)} | {x.reach.mean()*100:.0f}% | {oc.get('target', 0):.0f}% | {oc.get('stop', 0):.0f}% | {oc.get('close', 0):.0f}% | {x.exp.mean():.0f}% | {x.pct.mean():+.3f}% | {t_(x.pct):+.1f} | {x[x.day < cut].pct.mean():+.3f}% | {x[x.day >= cut].pct.mean():+.3f}% | {x.risk.median():.2f}% |")

L.append("\n## D. Where today opens relative to yesterday's profile\n\n| Open | Days | Day closed up | Average day return | t |\n|---|---|---|---|---|")
for loc in ("above VAH", "inside, above POC", "inside, below POC", "below VAL"):
    x = Dd[Dd["loc"] == loc]
    L.append(f"| {loc} | {len(x)} | {x.up.mean()*100:.0f}% | {x.ret.mean():+.2f}% | {t_(x.ret):+.1f} |")
L.append(f"| all days | {len(Dd)} | {Dd.up.mean()*100:.0f}% | {Dd.ret.mean():+.2f}% | {t_(Dd.ret):+.1f} |")
open("results/poc_study.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
