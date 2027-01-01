"""
Owner: Aryan Chirag
Purpose: Convert CSV to Parquet, provide reusable loaders, manage memory usage, and write manifests with checksums.
To do: Implement CSV-to-Parquet conversion, memory-conscious loading helpers, and SHA-256 manifest generation matching samples/manifests/manifest_sample.json.
OPEN: DuckDB or Polars.
Inputs: CSV/Parquet paths and dataset metadata (version, quarter, counts).
Outputs: Parquet files under data/interim/ or data/processed/ and manifest JSON under data/manifests/.
Depends on: prism.contracts, prism.data.logging_utils
Done when: Round-trip CSV-to-Parquet load matches source values and writes a valid manifest with SHA-256 checksum.
"""
