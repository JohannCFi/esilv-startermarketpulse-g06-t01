# Checkpoint C

## Student

- Name: Gabriel Edmond
- GitHub: @GabEdm974

## Contribution

- Branch: `docs/bloomberg-mapping`
- Main commits:
  - `cc5fe7e` — docs: map Bloomberg stage to MarketPulse
  - `eb8319a` — fix: address review feedback on Bloomberg mapping
- Pull Request: #10 `docs/bloomberg-mapping` -> `main` (reviewed and approved by @JohannCFi, merged)
- Reviewed Pull Request: #8 `feature/bloomberg-provider` by @JohannCFi

## Work completed

Wrote the TD09 Bloomberg field mapping (`docs/BLOOMBERG_FIELD_MAPPING.md`):
access mode (APPROVED_SAMPLE), instrument and benchmark identifiers
(`AAPL US Equity` -> AAPL, `SPX Index` -> SP500), mapping of the sample keys
to the canonical rows (date, ticker, open, high, low, close, volume),
validation against `data/sample/bloomberg_reference_expected.json`
(42 rows) and the TD10 handoff used to build `src/providers/bloomberg_provider.py`.

Reviewed the Bloomberg provider (PR #8): import-time test code, paths depending
on the working directory, unreachable code in the LIVE branch. The three points
were fixed before the merge.

Final provider mode shown in the evidence: Bloomberg stage - APPROVED_SAMPLE (not LIVE).

## Main difficulty

Keeping the mapping honest: the sample uses teaching wrapper keys
(`observation_date`, `close_value`, ...), not real Bloomberg LIVE field names,
so the document records only what was observed and does not invent LIVE fields.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png

## Clean run note

04_reproducible_run.png was captured from a fresh git clone of the team repository
in a temporary directory of my Codespace, with a new virtual environment,
`python -m pip install -r requirements.txt`, `python src/main.py` and
`python src/dashboard.py` (started for a few seconds).
Tested commit: 6113160 (final main), run on 2026-12-10.
