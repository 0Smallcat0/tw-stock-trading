# TW Stock Signal — a pre-registered timing experiment on Taiwan's 0050

[![CI](https://github.com/0Smallcat0/tw-stock-trading/actions/workflows/ci.yml/badge.svg)](https://github.com/0Smallcat0/tw-stock-trading/actions/workflows/ci.yml)
![Python 3.12](https://img.shields.io/badge/python-3.12-blue)
![mypy strict](https://img.shields.io/badge/mypy-strict-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A research program that asked one question with real money consequences:
**can a retail, long-only, public-data strategy beat buying and holding 0050
(Taiwan Top 50 ETF)?** It tried four pre-registered routes on 21+ years of
total-return data — trend-timing, leveraged ETFs, a low-volatility factor, and
the crypto program's best candidate run unchanged. **None met its
pre-registered claim.** We found no reason to leave buy-and-hold; we did not
prove it is best: the primary rule's Sharpe is 0.13 below 0050's, with a 95%
interval from −0.41 to +0.17.

**Status: the research program closed on 2026-10-16**, together with the
[crypto program](https://github.com/0Smallcat0/crypto-quant-signal/blob/main/docs/research/CLOSING_2026-10-16.md).
Nothing here is a signal to follow. The code and the verdicts stay up as a
reference.

**Corrected on 2026-12-23.** An outside review found bugs in two of the four
runs. The cross-market run had been locked in cash since 2011 by a risk pause,
and the low-volatility run skipped one session a month and ran past the sealed
date. Both were fixed and run again as new trials. Both still fail, with
different numbers, and the old rows stay in the registry.

The deliverables are the full backtesting system (data pipeline → strategy →
risk → paper execution → accounting), the anti-overfitting validation gate
that produced the verdicts, and the verdicts themselves.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/trial4_equity_drawdown_dark.png">
  <img alt="Equity and drawdown: 0050 exposure-ladder strategy vs buy-and-hold, 2004-2025"
       src="docs/assets/trial4_equity_drawdown_light.png">
</picture>

## Headline result (primary experiment, trial #4)

21.21 years of real 0050 total-return data (2004-04 → 2025-07), net of all
Taiwan trading costs (commission with minimum fee, sell-side transaction tax,
slippage), next-trading-day execution:

| | Strategy (exposure ladder) | 0050 buy-and-hold |
| --- | --- | --- |
| Final equity (100,000 TWD start) | 276,230 (+176%) | **787,034 (+687%)** |
| CAGR | 4.91%/yr | **10.21%/yr** |
| Max drawdown | **26.32%** | 55.75% (2008) |
| Ladder changes per year | 49.2 | 0 |
| Total costs paid | 71,771 TWD | — |

Pre-registered claim: drawdown ≤ 60% of benchmark's **and** CAGR within 3pp of
benchmark. Drawdown protection passed; the CAGR cost of 5.3pp/yr failed the
gate — 49 ladder changes a year is a whipsaw machine, and under Taiwan's
statutory cost structure the rule has no room to live. Per the pre-registered
stop rule, the production runtime was never built.
Full adjudication: [`docs/reports/TW_QUALIFICATION_VERDICT.md`](docs/reports/TW_QUALIFICATION_VERDICT.md).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/trial4_exposure_dark.png">
  <img alt="Target equity exposure ladder over 21 years: 1,043 changes"
       src="docs/assets/trial4_exposure_light.png">
</picture>

## Four pre-registered experiments, four verdicts

| Route | Pre-registered claim | Verdict | Decisive evidence |
| --- | --- | --- | --- |
| **TW** — trend-ensemble exposure ladder on 0050 | MaxDD ≤ 60% × B&H **and** CAGR ≥ B&H − 3pp | **FAIL** | Drawdown 26.3% vs 55.8% ✓, but CAGR −5.3pp ✗ (whipsaw) |
| **TW2** — leveraged ETF (00631L) 50/50 + cash, quarterly rebalance | CAGR ≥ B&H **and** MaxDD ≤ B&H | **FAIL** | −1.69pp/yr CAGR **and** deeper drawdown (56.0% vs 55.8%, incl. synthetic 2008) |
| **TW4** — low-volatility factor over a 2,150-stock survivorship-mitigated universe | CAGR ≥ B&H, MaxDD ≤ B&H, PBO ≤ 0.05, DSR ≥ 0.95 | **FAIL** | CAGR 8.54% vs 10.82%, and PBO 0.194 against a 0.05 bar; drawdown (52.1% vs 55.8%) and DSR (0.983) passed. Trials 26–37, which replace 10–21 |
| **XM** — the [sibling crypto program](https://github.com/0Smallcat0/crypto-quant-signal)'s best candidate, run here **unchanged** | Sharpe > B&H **and** MaxDD < B&H | **DID NOT TRANSFER** | Sharpe 0.08 vs 0.59; 100k TWD became 106,603 while 0050 rose 687%; drawdown (41.9% vs 55.8%) passed. Trial 25, which replaces the void trial 22 |

The fourth verdict is the most useful one this repository has produced, and
it is about the other repository. That program searched 133 registered
trials and found a configuration that cleared its deflation gate and a full
robustness battery. Run here **with zero re-tuning**, it made 6.6% in total
over 21 years in a market that rose 687%. The two arms differ in one
parameter — an exit rule worth **+0.06 Sharpe in crypto and −0.36 here**.
(Until 2026-12-23 this page said the rule lost 34% and that the exit was worth
−0.73. Those numbers came from the run that stood in cash after 2011.)

What did survive the crossing: the mid-channel variant, chosen on crypto data
and never tuned here, is positive in both markets (+0.44 here across 21 years,
cutting drawdown from 55.8% to 30.9%), and the two markets' daily returns
correlate **−0.004**. A fixed 50/50 combination of the same rule in both beats
either sleeve on Sharpe. Details:
[`CROSSMARKET_DONCHIAN_RESULT.md`](docs/research/CROSSMARKET_DONCHIAN_RESULT.md).

The failures are complementary, which is the finding: routes that beat the
benchmark's return blow through its drawdown (TW2), and routes that contain
drawdown give up too much return (TW, TW4). The no-free-lunch held in both
directions — established on self-built, cross-validated data with fishing
forbidden by pre-registration.

Reports: [`TW2_LEVERAGE_VERDICT.md`](docs/reports/TW2_LEVERAGE_VERDICT.md) ·
[`TW4_LOWVOL_VERDICT.md`](docs/reports/TW4_LOWVOL_VERDICT.md) ·
adversarial audit by separate AI agents [`TW_VERDICT_AUDIT_2026-07-04.md`](docs/reports/TW_VERDICT_AUDIT_2026-07-04.md)
(research reports are written in Traditional Chinese).

## Research methodology — why a FAIL is a result, not an accident

The validation gate ([`docs/contracts/VALIDATION_GATE_CONTRACT.md`](docs/contracts/VALIDATION_GATE_CONTRACT.md))
was designed before results existed, so a good-looking backtest could not
negotiate its way past it:

- **Pre-registration.** Primary claims and tolerances written down before any
  backtest ran; failed claims stop the project by rule, not by judgment.
- **Append-only trial registry.** Every backtest run counts toward N and is
  recorded with config hash and code version
  ([`trial_registry.jsonl`](docs/reports/research/trial_registry.jsonl): 38
  rows, N=6 on the primary route — runs later found invalid stay visible).
- **Single-use locked holdout.** Data after 2025-07-03 is sealed
  ([`holdout_lock.json`](docs/reports/research/holdout_lock.json)), and no
  registered 0050 timing trial used it. It is not a clean exam, though: the
  leverage report published results through 2026, and the first low-volatility
  run went past the date.
- **Overfitting statistics.** CSCV/PBO (probability of backtest overfitting)
  and Deflated Sharpe Ratio gate the factor experiment. PBO asks whether
  picking the best setting is reliable, not whether an edge exists: a family in
  which every setting works equally well would fail it too.
- **Adversarial audit.** Separate AI agents, working read-only, were asked to
  overturn the primary verdict and could not: a full replay reproduced it and
  the benchmark rebuilt from outside sources deviated 0.0pp. Their claim that
  no cost world passes was wrong: with no costs at all the rule reaches the
  CAGR bar (7.75% against 7.22%), and with the statutory tax alone it misses
  (6.99%). [`run_headline_checks.py`](scripts/run_headline_checks.py) prints both.
- **Lookahead discipline.** Dual price series (signals read dividend/split-
  adjusted data; accounting reads raw), 200-close warmup, decisions execute
  next trading day — enforced by golden tests, not convention.
- **Survivorship bias, disclosed.** The factor universe's survivorship mitigation is
  disclosed with direction-of-bias reasoning: the bias only flatters returns,
  so the return FAIL is *a fortiori* robust.

## Engineering

```mermaid
flowchart LR
    subgraph pipeline [Daily decision pipeline]
        direction LR
        data --> features --> strategy --> portfolio --> risk --> execution --> accounting
    end
    domain[domain — pure shared types] -.-> pipeline
    backtest[backtest — trial registry + locked holdout] -.replays.-> pipeline
    api[api — read-only dashboard] -.reads.-> accounting
```

- **Layer boundaries are checked in CI.** 15 import-linter contracts
  (strategy cannot size or trade, risk sees only supplied facts, execution is
  paper-only, API is read-only) run together with `mypy --strict` (64
  modules) and ruff.
- **388 offline tests** run in under half a minute; network-dependent tests are marked and
  excluded from CI.
- **Taiwan market realism.** Corporate-action adjustment factors built from
  official rows; ROC-era date parsing (three boundary formats); an exchange
  calendar that models typhoon closures, make-up workdays, and multi-session
  halts; tick-bracket price rounding; commission floor and instrument-specific
  sell-side tax.
- **Safe by construction.** Keyless public data only (TWSE / FinMind
  anonymous). No broker API, no credentials, no real orders — permanently, by
  product definition. A 100,000 TWD virtual account is the scoreboard.
- Architecture is shared with the crypto sibling project this was forked from;
  the market semantics (calendar, costs, corporate actions, dual series) are
  Taiwan's. System map: [`tw_quant_architecture.md`](tw_quant_architecture.md).

## Repository map

| Path | What lives there |
| --- | --- |
| `src/` | Layered system: `domain`, `data`, `features`, `strategy`, `portfolio`, `risk`, `execution`, `accounting`, `backtest`, `factor`, `leverage`, `api`, … |
| `docs/contracts/` | Behavioral contracts (validation gate, risk gate, strategy, universe, data adapter) |
| `docs/research/` | Pre-registrations and design research, including the [multi-engine allocation research](docs/research/MULTI_ENGINE_FRAMEWORK_RESEARCH.md) |
| `docs/reports/` | Verdicts, adversarial audit, trial registry, per-trial return series |
| `scripts/` | Backfill, ingestion, registered backtest CLIs, chart generation |
| `tests/` | 388 offline tests mirroring the `src/` layout |

## Reproduce

Python 3.12, Windows or POSIX:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[dev]" -c requirements\constraints-dev.txt
```

Verification (same commands CI runs):

```powershell
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
.\.venv\Scripts\python.exe -m mypy --strict src/
.\.venv\Scripts\lint-imports
.\.venv\Scripts\python.exe -m pytest -m "not network" tests -q
```

The README charts rebuild from committed artifacts (per-trial daily returns +
benchmark series) and refuse to render unless they reproduce the adjudicated
headline numbers:

```powershell
.\.venv\Scripts\python.exe -m pip install matplotlib
.\.venv\Scripts\python.exe scripts\make_readme_charts.py
```

Re-running the primary backtest needs only public data: no account, no key,
no database. The first command downloads 0050's history from FinMind and TWSE
(about ten minutes, most of it waiting out TWSE's rate limit). The second
replays the primary rule and registers the run as a new trial in
`trial_registry.jsonl`:

```powershell
.\.venv\Scripts\python.exe -m scripts.ingest_public_ohlcv
.\.venv\Scripts\python.exe -m scripts.run_backtest
```

A rerun from a fresh clone on 2026-10-22 ended at 275,874 TWD with a 26.32%
drawdown, against trial #4's 276,230 and 26.32%; the benchmark matched to the
TWD (787,034).

## If the program restarts

A **multi-engine cross-market allocator** (low-correlation return engines
under shrinkage risk parity + fractional Kelly) was researched but not built:
[`docs/research/MULTI_ENGINE_FRAMEWORK_RESEARCH.md`](docs/research/MULTI_ENGINE_FRAMEWORK_RESEARCH.md).
It would enter as a new pre-registered experiment, with its exam set on data
recorded after its registration.

## License

MIT — see [`LICENSE`](LICENSE).
