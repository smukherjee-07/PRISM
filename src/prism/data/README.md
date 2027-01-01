# PRISM Data Pipeline (`src/prism/data`)

Owner: Aryan Chirag.

## ETL Steps

- TODO: Document step-by-step flow: ingest (`data/raw/`), filter (`ST12000NM0008` and required columns to `data/interim/`), clean, validate against `contracts.py`, write Parquet and manifest with SHA-256 checksum to `data/manifests/`.

## Input / Output Interface

- TODO: Reference `samples/cleaned_data_sample.csv` (`date, serial_number, model, capacity_bytes, failure, smart_5_raw, smart_187_raw, smart_188_raw, smart_197_raw, smart_198_raw`).
- TODO: Reference `samples/manifests/manifest_sample.json`.

## How to Re-run

- TODO: Document re-running `scripts/run_etl.py` for a single quarter safely.
- OPEN: DuckDB or Polars choice for ETL processing.
