"""
Owner: Subhradip Roy
Purpose: Verify schema contract compliance (required columns, invalid columns, and data types).
To do: Write tests asserting required columns exist, invalid/unexpected columns are rejected, and column types match contracts.py.
Inputs: Sample/synthetic DataFrames and prism.contracts.
Outputs: Pytest pass/fail results.
Depends on: prism.contracts, prism.data.validate
Done when: Schema checks catch missing columns, extra invalid columns, and wrong dtypes.
"""
