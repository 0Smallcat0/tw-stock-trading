"""Two checks on the headline result. Neither searches for a rule nor registers a trial.

1. Cost worlds: the primary rule at real costs, with the statutory tax only, and
   with no costs at all, against the pre-registered CAGR bar (0050 minus 3 points).
   The 2026-07-04 audit said even the zero-cost world misses the bar; it does not.
2. How sure is "it lost to 0050"? A paired block bootstrap of trial 4's daily
   returns against the benchmark's, from the committed return series.
"""

from __future__ import annotations

import json
import math
import random
import statistics
from decimal import Decimal
from pathlib import Path

from src.backtest import BacktestParameters, run_backtest
from src.backtest.holdout import load_holdout
from src.config import load_config
from src.data import adjusted_candle_file_name, read_candles_jsonl

SYMBOL = "0050"
RESEARCH = Path("docs/reports/research")
SESSIONS_PER_YEAR = 245.97
BLOCK = 60
RESAMPLES = 2000
ZERO = Decimal(0)


def cagr(final: Decimal, initial: Decimal, years: float) -> float:
    return math.pow(final / initial, 1 / years) - 1


def cost_worlds() -> None:
    config = load_config(Path("configs/runtime/paper_runtime.yaml"))
    lock = load_holdout(RESEARCH / "holdout_lock.json")
    if lock is None:
        raise SystemExit("no holdout lock: the window of the primary run is unknown")
    holdout = lock.holdout_start
    path = Path("data/candles") / adjusted_candle_file_name(SYMBOL, "1d")
    candles = {SYMBOL: tuple(c for c in read_candles_jsonl(path) if c.close_time < holdout)}
    real = (
        config.execution.effective_commission_bps,
        config.execution.min_fee_twd,
        config.execution.sell_tax_bps_etf,
        config.execution.slippage_bps,
    )
    worlds = {
        "real costs": real,
        "tax only": (ZERO, ZERO, real[2], ZERO),
        "no costs": (ZERO, ZERO, ZERO, ZERO),
    }
    for name, (commission, min_fee, tax, slippage) in worlds.items():
        result = run_backtest(
            candles,
            parameters=BacktestParameters(
                risk_budgets={SYMBOL: Decimal(1)},
                initial_cash=config.account.initial_cash,
                account_id="headline-check",
                commission_bps=commission,
                min_fee=min_fee,
                sell_tax_bps_etf=tax,
                sell_tax_bps_stock=tax,
                slippage_bps=slippage,
                quantity_step=config.execution.quantity_step,
                min_notional_twd=config.risk.min_notional_twd,
                max_drawdown_fraction=config.risk.max_drawdown_fraction,
                daily_loss_pause_fraction=config.risk.daily_loss_pause_fraction,
                disaster_single_day_drop_fraction=config.risk.disaster_single_day_drop_fraction,
                disaster_multi_session_count=config.risk.disaster_multi_session_count,
                disaster_multi_session_drop_fraction=(
                    config.risk.disaster_multi_session_drop_fraction
                ),
                stale_data_max_age_seconds=config.risk.stale_data_max_age_seconds,
                enforce_price_tick=False,
            ),
        )
        curve, metrics = result.equity_curve, result.metrics
        years = (curve[-1].close_time - curve[0].close_time).days / 365.25
        initial = config.account.initial_cash
        bar = cagr(metrics.benchmark_final_equity, initial, years) - 0.03
        own = cagr(metrics.final_equity, initial, years)
        verdict = "reaches the bar" if own >= bar else "misses the bar"
        print(
            f"{name:10}  CAGR {own:6.2%}  bar {bar:6.2%}  {verdict}  "
            f"max drawdown {float(metrics.max_drawdown_fraction):.2%}"
        )


def sharpe(returns: list[float]) -> float:
    return statistics.fmean(returns) / statistics.stdev(returns) * math.sqrt(SESSIONS_PER_YEAR)


def paired_bootstrap() -> None:
    strategy: list[float] = json.loads(
        (RESEARCH / "trial_returns" / "trial-000004.json").read_text(encoding="utf-8")
    )["daily_returns"]
    benchmark: list[float] = json.loads(
        (RESEARCH / "benchmark_returns" / "trial-000004_benchmark.json").read_text(encoding="utf-8")
    )["daily_returns"]
    size = len(strategy)
    if len(benchmark) != size:
        raise SystemExit(f"{size} strategy days against {len(benchmark)} benchmark days")
    rng = random.Random(4)
    gaps = []
    for _ in range(RESAMPLES):
        days = [
            (start + step) % size
            for start in (rng.randrange(size) for _ in range(size // BLOCK + 1))
            for step in range(BLOCK)
        ][:size]
        gaps.append(sharpe([strategy[i] for i in days]) - sharpe([benchmark[i] for i in days]))
    gaps.sort()
    low, high = gaps[int(0.025 * RESAMPLES)], gaps[int(0.975 * RESAMPLES)]
    print(
        f"Sharpe {sharpe(strategy):.3f} against {sharpe(benchmark):.3f}: gap "
        f"{sharpe(strategy) - sharpe(benchmark):+.2f}, 95% interval [{low:+.2f}, {high:+.2f}]"
    )


if __name__ == "__main__":
    cost_worlds()
    paired_bootstrap()
