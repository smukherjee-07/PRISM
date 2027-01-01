"""
Owner: Aryan Chirag
Purpose: Filter raw quarterly Backblaze data to keep only ST12000NM0008 rows and needed columns.
To do: Select target model and required columns from contracts.py; write filtered output to data/interim/.
OPEN: DuckDB or Polars.
Inputs: Raw quarterly CSV files from data/raw/.
Outputs: Filtered interim dataset under data/interim/.
Depends on: prism.contracts, prism.data.parquet_io, prism.data.logging_utils
Done when: Only ST12000NM0008 rows and contracted columns are written to data/interim/ with low memory usage.
"""
