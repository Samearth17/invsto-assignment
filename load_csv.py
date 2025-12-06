# load_csv.py
import csv
from datetime import datetime

from app.db import insert_ohlcv_many


def load_csv(path: str = "data/HINDALCO_1D.csv"):
    rows = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        # CSV columns expected: datetime, close, high, low, open, volume, instrument
        for r in reader:
            # Skip empty rows
            if not r.get("datetime"):
                continue
            rows.append({
                "datetime": datetime.fromisoformat(r["datetime"]),
                "open": float(r["open"]),
                "high": float(r["high"]),
                "low": float(r["low"]),
                "close": float(r["close"]),
                "volume": int(r["volume"]),
            })

    print(f"Loaded {len(rows)} rows from CSV, inserting into DB...")
    insert_ohlcv_many(rows)
    print("Done.")


if __name__ == "__main__":
    load_csv()
