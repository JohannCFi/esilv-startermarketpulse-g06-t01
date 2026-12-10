# Checkpoint C

## Student

- Name: Paul Gouret
- GitHub: @PGTheDream

## Contribution

- Branch: feature/dash-dashboard
- Main commits:
  - d431b53
  - 3f5c666
- Pull Request: #21
- Reviewed Pull Request: #19

## Work completed

Built the final Dash dashboard (src/dashboard.py) that only reads the shared build_market_snapshot() and shows instrument, benchmark, lookback, interval, both period returns, relative performance and the base 100 chart. Reviewed PR #19 (Bloomberg provider boundary). Final provider mode shown in the evidence: Bloomberg stage - APPROVED_SAMPLE (not LIVE).

## Main difficulty

My main difficulty was adapting my dashboard after PR #19 changed main.py: I had to rebase and replace my own build_view() by build_market_snapshot() so that dashboard.py no longer fetches or computes anything.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png

## Clean run note

04_reproducible_run.png was captured from a fresh git clone of the team repository in a temporary directory of my Codespace, with a new virtual environment, python -m pip install -r requirements.txt, python src/main.py (first 12 lines shown) and python src/dashboard.py (started for a few seconds). Tested commit: 396742d (final main, merge of PR #23), fresh clone, new venv, run on 2026-12-10.
