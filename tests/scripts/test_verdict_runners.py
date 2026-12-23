"""The two verdict runners repaired on 2026-12-23: what each may see and how it scales."""

from __future__ import annotations

import sys
from datetime import date
from decimal import Decimal
from itertools import pairwise
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from scripts.run_crossmarket_donchian import _buy_and_hold, parse_args
from scripts.run_lowvol_backtest import HOLDOUT, START, sealed_calendar
from src.factor import FactorParameters, RawSeries, select_schedule, simulate


def test_the_low_vol_run_never_marks_a_basket_inside_the_holdout() -> None:
    days = tuple(
        day
        for day in (date.fromordinal(HOLDOUT.toordinal() + offset) for offset in range(-200, 200))
        if day.weekday() < 5
    )
    closes = tuple(100.0 + (i % 2) for i in range(len(days)))
    raw = {"X": RawSeries("X", days, closes, tuple(1e9 for _ in days))}
    params = FactorParameters(n=1, lookback_days=20, liquidity_window=5)

    calendar = sealed_calendar(raw)
    assert calendar[-1] < HOLDOUT < days[-1]
    plans = select_schedule(raw, calendar, START, calendar[-1], params)
    result = simulate(plans, {"X": dict(zip(days, closes, strict=True))}, calendar, params)
    assert result.end == calendar[-1]


def test_buy_and_hold_is_annualized_with_the_sessions_it_has() -> None:
    closes = [Decimal(100)]
    for i in range(491):
        closes.append(closes[-1] * (Decimal("1.011") if i % 2 else Decimal("0.99")))
    returns = [float(b / a) - 1 for a, b in pairwise(closes)]
    mean = sum(returns) / len(returns)
    stdev = (sum((r - mean) ** 2 for r in returns) / (len(returns) - 1)) ** 0.5
    sharpe = float(_buy_and_hold(closes, years=2.0)["annualized_sharpe"])
    assert sharpe == pytest.approx(mean / stdev * 246**0.5, abs=1e-5)  # not 365


def test_the_cross_market_run_leaves_the_operator_pause_off(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(sys, "argv", ["run"])
    assert parse_args().with_drawdown_pause is False
