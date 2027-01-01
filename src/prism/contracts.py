"""
Owner: Soumallaya (Aryan Chirag co-reviews)
Purpose: Single source of truth for PRISM data contracts and shared constants.
To do: Define column names, target drive model string (ST12000NM0008), SMART attribute list (5, 187, 188, 197, 198), 30-day prediction window, 30-day gap between splits, label rule, prediction columns, and result columns.
OPEN: Whether the row on the failure day is labelled, excluded, or counted as positive (suggested: fail_30d = 1 when failure is 1 to 30 days after the row date, and exclude the failure day row).
OPEN: Exact dates for train, validation, and test splits.
OPEN: Alert threshold.
OPEN: Rolling window lengths.
Inputs: None (constants and schema definitions only).
Outputs: Shared contract definitions imported by data, features, models, evaluation, feeds, app, and tests.
Depends on: Standard library only.
Done when: All modules reference contracts.py with no duplicated schema definitions, and Aryan Chirag has co-reviewed it.
"""
