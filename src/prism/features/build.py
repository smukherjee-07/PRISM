"""
Owner: Anway Basu
Purpose: Combine fail_30d labels and rolling features into the modelling feature table.
To do: Merge label and rolling feature outputs; document candidate predictors and potential leakage risks.
OPEN: Whether the row on the failure day is labelled, excluded, or counted as positive; rolling window lengths.
Inputs: Cleaned drive data from data/interim/.
Outputs: Labelled feature table written to data/processed/.
Depends on: prism.contracts, prism.features.labels, prism.features.rolling
Done when: Output table contains contracted identifiers, SMART features, rolling features, and fail_30d with no leakage columns.
"""
