# Architecture

Owner: Ansh Tiwari (using notes from each module owner).

## Data Flow

- TODO: Diagram/describe Layer 1 flow (`data/raw/` -> `data/interim/` -> `data/processed/` -> `outputs/` -> `app/risk_replay.py` and `experiments/`).
- TODO: Diagram/describe Layer 2 flow (`aws`/`gcp`/`github`/`cloudflare` feeds -> `data/snapshots/` runtime cache -> `app/status_radar.py`).

## Folder Owners

- TODO: List owner for each top-level folder and `src/prism/` subpackage.

## Interfaces

- TODO: Document file-based contracts from `samples/`:
  - `cleaned_data_sample.csv` (Aryan -> Anway)
  - `predictions_sample.csv` (Soumallaya -> Rudraksha)
  - `results_sample.csv` (Soumallaya -> Ansh)
  - `status_sample.json` (Rudraksha mock)
  - `manifests/manifest_sample.json` (Aryan)
- Note: The Streamlit app never imports training code.

## Open Decisions

- OPEN: Whether the row on the failure day is labelled, excluded, or counted as positive.
- OPEN: Exact dates for train, validation, and test.
- OPEN: Alert threshold.
- OPEN: Rolling window lengths.
- OPEN: DuckDB or Polars; Plotly or Altair.
