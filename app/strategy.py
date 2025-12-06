# app/strategy.py
from typing import List, Optional, Dict
from datetime import datetime


def moving_average(values: List[float], window: int) -> List[Optional[float]]:
    """
    Simple moving average. First window-1 values are None.
    """
    if window <= 0:
        raise ValueError("window must be > 0")

    result: List[Optional[float]] = []
    running_sum = 0.0

    for i, v in enumerate(values):
        running_sum += v
        if i >= window:
            running_sum -= values[i - window]
        if i + 1 < window:
            result.append(None)
        else:
            result.append(running_sum / window)

    return result


def moving_average_crossover(
    dates: List[datetime],
    closes: List[float],
    short_window: int = 20,
    long_window: int = 50,
) -> Dict:
    """
    Simple moving average crossover strategy:
    - Buy when short MA crosses above long MA
    - Sell when short MA crosses below long MA
    Returns performance metrics and signal list as a dict.
    """
    if len(dates) != len(closes):
        raise ValueError("dates and closes must have same length")

    if long_window <= short_window:
        raise ValueError("long_window must be > short_window")

    short_ma = moving_average(closes, short_window)
    long_ma = moving_average(closes, long_window)

    position = 0  # 0 = out, 1 = long
    entry_price = 0.0
    num_trades = 0
    wins = 0
    equity = 1.0  # start with 1 unit of capital
    signals: List[Dict] = []

    for i in range(len(closes)):
        s = short_ma[i]
        l = long_ma[i]

        if s is None or l is None:
            continue

        # BUY signal
        if s > l and position == 0:
            position = 1
            entry_price = closes[i]
            num_trades += 1
            signals.append({
                "date": dates[i].isoformat(),
                "signal": "BUY",
                "price": closes[i],
            })

        # SELL signal
        elif s < l and position == 1:
            position = 0
            exit_price = closes[i]
            ret = exit_price / entry_price
            equity *= ret
            if ret > 1:
                wins += 1
            signals.append({
                "date": dates[i].isoformat(),
                "signal": "SELL",
                "price": closes[i],
            })

    # Close any open position at last price
    if position == 1:
        exit_price = closes[-1]
        ret = exit_price / entry_price
        equity *= ret
        if ret > 1:
            wins += 1
        num_trades += 1
        signals.append({
            "date": dates[-1].isoformat(),
            "signal": "SELL",
            "price": closes[-1],
        })

    total_return_pct = (equity - 1.0) * 100.0

    if closes:
        buy_and_hold_return = closes[-1] / closes[0] - 1.0
        buy_and_hold_return_pct = buy_and_hold_return * 100.0
    else:
        buy_and_hold_return_pct = 0.0

    win_rate_pct = (wins / num_trades * 100.0) if num_trades > 0 else 0.0

    return {
        "short_window": short_window,
        "long_window": long_window,
        "total_return_pct": total_return_pct,
        "buy_and_hold_return_pct": buy_and_hold_return_pct,
        "num_trades": num_trades,
        "win_rate_pct": win_rate_pct,
        "signals": signals,
    }
