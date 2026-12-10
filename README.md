# MarketPulse - Team G06-T01

ESILV A4 - Python / Git / Linux module (MESIFI472326).

## What is MarketPulse?

MarketPulse compares one instrument with one benchmark over a short period and reports the result both in the terminal and in a Dash dashboard.

- Instrument: AAPL (Apple Inc.)
- Benchmark: S&P 500 (SP500)
- Lookback: 1 month
- Interval: Daily
- Output: instrument return, benchmark return, relative performance (percentage points) and a base 100 comparison.

## Data provider / mode

The default and final authorised mode is Bloomberg stage - APPROVED_SAMPLE. It reads the approved sample files under data/sample/. It is not a LIVE Bloomberg connection.

Yahoo Finance via yfinance is also supported and returns live data:

```bash
MARKETPULSE_PROVIDER=yahoo python src/main.py
```

Expected figures with the approved sample: AAPL +6.48 %, SP500 +2.15 %, relative performance +4.33 pp (2026-09-01 to 2026-09-30).

## Architecture

```text
providers -> canonical rows -> analytics.py -> build_market_snapshot() -> terminal (main.py) / Dash (dashboard.py)
```

dashboard.py only reads the snapshot: it does not call a provider and does not compute any return.

## Install and run

```bash
git clone https://github.com/JohannCFi/esilv-startermarketpulse-g06-t01.git
cd esilv-startermarketpulse-g06-t01
python -m pip install -r requirements.txt
python src/main.py
python src/dashboard.py
```

The dashboard listens on port 8050 (http://localhost:8050).

## Environment constraint

No Bloomberg credential is needed or stored. The Yahoo mode needs internet access. Nothing secret is committed.

## Evidence

Checkpoint evidence is in evidence/checkpoint-a, evidence/checkpoint-b and evidence/checkpoint-c, one folder per GitHub username. The rules are in docs/04_CHECKPOINTS_AND_EVIDENCE.md.

## Team

See TEAM.md. Contribution rules: CONTRIBUTING.md. Course documents: docs/.
