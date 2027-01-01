"""
Owner: Anway Basu
Purpose: Build backward-only rolling features per drive for SMART 5, 187, 188, 197, and 198.
To do: Sort each drive chronologically across quarters and compute rolling statistics using only current and past rows of the same drive.
OPEN: Rolling window lengths.
Inputs: Cross-quarter cleaned drive data containing the five contracted SMART attributes.
Outputs: Feature frame with backward-only rolling columns per drive.
Depends on: prism.contracts
Done when: No rolling feature uses future rows or leaks across different drives; passes tests/test_split_leakage.py.
"""
