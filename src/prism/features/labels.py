"""
Owner: Anway Basu
Purpose: Compute the fail_30d target label per contract, joining each drive's history across quarters.
To do: Join drive timelines across quarterly files; assign fail_30d for failures within 30 days; drop rows with less than 30 days of future data unless failure within that window is already known.
OPEN: Whether the row on the failure day is labelled, excluded, or counted as positive (suggested: fail_30d = 1 when failure is 1 to 30 days after the row date, and exclude the failure day row).
Inputs: Cleaned drive data across quarters from data/interim/.
Outputs: Drive rows with fail_30d target column and unknown-label rows excluded.
Depends on: prism.contracts
Done when: Edge cases (30-day window boundaries, cross-quarter joins, right-censoring) pass tests/test_labels.py.
"""
