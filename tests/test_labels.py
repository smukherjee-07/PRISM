"""
Owner: Subhradip Roy
Purpose: Test fail_30d label logic on 30-day window edges, quarter boundaries, and unknown/censored labels.
To do: Write unit tests covering exact 1-day and 30-day boundaries, drives spanning multiple quarters, and exclusion of rows with <30 days of future data unless failure is known.
OPEN: Whether the row on the failure day is labelled, excluded, or counted as positive.
Inputs: Synthetic multi-quarter drive timelines.
Outputs: Pytest pass/fail results.
Depends on: prism.contracts, prism.features.labels
Done when: All edge cases, quarter joins, and censoring rules pass reliably.
"""
