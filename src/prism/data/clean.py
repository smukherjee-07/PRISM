"""
Owner: Aryan Chirag
Purpose: Clean missing values and duplicate (serial_number, date) rows while preserving real failures.
To do: Handle missing values and duplicates without filling from future rows; ensure genuine failure=1 rows are never dropped.
Inputs: Filtered interim drive data from data/interim/.
Outputs: Cleaned drive dataset matching samples/cleaned_data_sample.csv.
Depends on: prism.contracts, prism.data.logging_utils
Done when: Duplicate drive-date rows are resolved, real failures are kept, and no backward/future leakage is introduced.
"""
