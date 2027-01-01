"""
Owner: Anway Basu
Purpose: Thin CLI runner to build the labelled feature table from cleaned drive data (no business logic).
To do: Parse CLI arguments, load cleaned data, run label and rolling feature builders, and write output table to data/processed/.
Inputs: Cleaned Parquet files from data/interim/ across quarters.
Outputs: Labelled feature table written to data/processed/.
Depends on: prism.contracts, prism.data.parquet_io, prism.features.labels, prism.features.rolling, prism.features.build
Done when: Single command reads cleaned quarterly data across drives and writes the validated feature table to data/processed/.
"""
