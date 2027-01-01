"""
Owner: Aryan Chirag
Purpose: Thin CLI runner for the quarterly ETL pipeline (no business logic).
To do: Parse a quarter argument and invoke ingest, filter, clean, validate, and Parquet export steps.
Inputs: Quarter identifier (e.g., Q4_2025) from CLI arguments; raw Backblaze archive location.
Outputs: Filtered/cleaned Parquet files and manifest under data/interim/ and data/manifests/.
Depends on: prism.contracts, prism.data.ingest, prism.data.filter, prism.data.clean, prism.data.validate, prism.data.parquet_io, prism.data.logging_utils
Done when: Running for one quarter completes download/locate, filter, clean, validate, and Parquet write end-to-end safely on re-run.
"""
