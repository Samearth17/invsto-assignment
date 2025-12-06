# app/schemas.py
import datetime as dt
from typing import List, Dict
from pydantic import BaseModel, Field


class OHLCVIn(BaseModel):
    # Field name is 'datetime', type is dt.datetime
    datetime: dt.datetime = Field(..., description="Candle timestamp")
    open: float
    high: float
    low: float
    close: float
    volume: int


class OHLCVOut(OHLCVIn):
    """
    Same fields as input for now.
    """
    pass


class StrategyPerformance(BaseModel):
    short_window: int
    long_window: int
    total_return_pct: float
    buy_and_hold_return_pct: float
    num_trades: int
    win_rate_pct: float
    signals: List[Dict]
