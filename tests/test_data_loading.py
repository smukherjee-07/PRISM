"""
Owner: Subhradip Roy
Purpose: Test data loaders and CSV-to-Parquet round-trip integrity.
To do: Write tests verifying reusable loaders and Parquet round-trip equality (values, row counts, dtypes, manifests).
Inputs: Small fake CSV files (e.g., samples/cleaned_data_sample.csv) and temporary directories.
Outputs: Pytest pass/fail results.
Depends on: prism.data.parquet_io
Done when: Round-trip CSV -> Parquet -> load preserves rows, values, and checksums.
"""
