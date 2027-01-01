"""
Owner: Subhradip Roy
Purpose: Test handling of bad data quality inputs such as missing values and duplicate drive-date rows.
To do: Write tests with synthetic missing SMART values, duplicate (serial_number, date) entries, and failure rows to verify clean/validate behavior.
Inputs: Synthetic bad-quality datasets.
Outputs: Pytest pass/fail results.
Depends on: prism.data.clean, prism.data.validate
Done when: Cleaning keeps real failures, resolves duplicates without future leakage, and validation flags bad inputs.
"""
