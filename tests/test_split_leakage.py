"""
Owner: Subhradip Roy
Purpose: Test chronological split ordering, 30-day gaps, and absence of future data in rolling features.
To do: Verify train < val < test with >=30-day gaps between periods; verify modifying future rows never changes past rolling feature values.
OPEN: Exact dates for train, validation, and test; rolling window lengths.
Inputs: Synthetic time-series drive datasets.
Outputs: Pytest pass/fail results.
Depends on: prism.contracts, prism.features.rolling, prism.models.split
Done when: Temporal ordering, gap enforcement, and backward-only rolling behavior are verified leak-free.
"""
