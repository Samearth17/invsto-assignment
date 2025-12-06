from fastapi import FastAPI, HTTPException
from typing import List

from app.db import init_db, fetch_all_ohlcv, insert_ohlcv_many
from app.schemas import OHLCVIn, OHLCVOut, StrategyPerformance
from app.strategy import moving_average_crossover

app = FastAPI(title="Invsto Assignment API")


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/data", response_model=List[OHLCVOut])
def get_data():
    rows = fetch_all_ohlcv()
    return rows


@app.post("/data", response_model=dict)
def post_data(data: List[OHLCVIn]):
    if not data:
        raise HTTPException(status_code=400, detail="No data provided")
    rows = [d.model_dump(mode="python") for d in data]
    insert_ohlcv_many(rows)
    return {"inserted": len(rows)}


@app.get("/strategy/performance", response_model=StrategyPerformance)
def get_strategy_performance(short_window: int = 20, long_window: int = 50):
    if short_window <= 0 or long_window <= 0:
        raise HTTPException(status_code=400, detail="windows must be > 0")

    rows = fetch_all_ohlcv()
    if not rows:
        raise HTTPException(status_code=400, detail="No data available")

    dates = [r["datetime"] for r in rows]
    closes = [float(r["close"]) for r in rows]

    # Core logic:
    result_dict = moving_average_crossover(
        dates=dates,
        closes=closes,
        short_window=short_window,
        long_window=long_window,
    )

    # Make sure we ALWAYS return a StrategyPerformance object
    return StrategyPerformance(**result_dict)
