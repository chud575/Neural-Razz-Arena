"""Download Coinbase candles with several threads (for long 1-minute / 5-minute histories).

    python fetch_threaded.py BTC-USD 60 2024-12-01 out.csv      # 1-minute candles since Dec 2024
"""
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

import pandas as pd
import requests

URL = "https://api.exchange.coinbase.com/products/{}/candles"
product, gran, start, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]


def one(t0):
    sess = requests.Session()
    sess.headers["User-Agent"] = "backtest-research/1.0"
    for attempt in range(8):
        try:
            r = sess.get(URL.format(product), params={"granularity": gran, "start": t0.isoformat(), "end": (t0 + timedelta(seconds=gran * 299)).isoformat()}, timeout=30)
            if r.status_code == 200:
                time.sleep(0.15)
                return r.json()
        except Exception:
            pass
        time.sleep(0.5 + 1.6 ** attempt)
    print("FAILED", t0, flush=True)
    return []


t0 = datetime.fromisoformat(start).replace(tzinfo=timezone.utc)
end = datetime.now(timezone.utc)
chunks = []
while t0 < end:
    chunks.append(t0)
    t0 += timedelta(seconds=gran * 300)
rows = []
with ThreadPoolExecutor(5) as ex:
    for k, res in enumerate(ex.map(one, chunks)):
        rows += res
        if k % 500 == 0:
            print(product, gran, k, len(chunks), flush=True)
df = pd.DataFrame(rows, columns=["time", "low", "high", "open", "close", "volume"]).drop_duplicates("time")
df["time"] = pd.to_datetime(df.time, unit="s")
df.sort_values("time").set_index("time")[["open", "high", "low", "close", "volume"]].to_csv(out)
print(product, gran, "rows", len(df), flush=True)
