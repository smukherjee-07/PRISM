"""
Owner: Soumallaya
Purpose: Perform chronological train, validation, and test splits with 30-day gaps between periods.
To do: Split processed feature table strictly by date with a 30-day purge gap between train/val and val/test to prevent temporal leakage.
OPEN: Exact dates for train, validation, and test.
Inputs: Labelled feature table from data/processed/.
Outputs: Chronologically separated train, validation, and test splits.
Depends on: prism.contracts
Done when: Date ordering and 30-day gaps are enforced and verified by tests/test_split_leakage.py.
"""
