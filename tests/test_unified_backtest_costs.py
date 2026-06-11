import pandas as pd

from src.backtest.unified_backtest import simulate_trade


def _bars():
    return pd.DataFrame(
        [
            {"open": 100, "high": 100, "low": 100, "close": 100},
            {"open": 100, "high": 112, "low": 94, "close": 101},
        ],
        index=pd.to_datetime(["2026-01-01", "2026-01-02"]),
    )


def test_same_bar_defaults_to_adverse_stop_for_long():
    out = simulate_trade(_bars(), pd.Timestamp("2026-01-01"), 1, 100, 95, 110, 5)
    assert out["exit_reason"] == "stop_same_bar"
    assert out["exit_price"] == 95
    assert out["pnl_pct"] == -0.05


def test_cost_bps_is_round_trip_drag():
    bars = pd.DataFrame(
        [
            {"open": 100, "high": 100, "low": 100, "close": 100},
            {"open": 100, "high": 111, "low": 99, "close": 110},
        ],
        index=pd.to_datetime(["2026-01-01", "2026-01-02"]),
    )
    out = simulate_trade(bars, pd.Timestamp("2026-01-01"), 1, 100, 95, 110, 5, cost_bps=5)
    assert out["exit_reason"] == "target"
    assert round(out["gross_pnl_pct"], 4) == 0.1
    assert round(out["pnl_pct"], 4) == 0.099
