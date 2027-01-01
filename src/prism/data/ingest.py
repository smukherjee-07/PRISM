"""
Owner: Aryan Chirag
Purpose: Download or locate quarterly Backblaze archives one quarter at a time.
To do: Handle archive retrieval/lookup safely for re-runs without duplicating or corrupting raw files; support Q4 2025 through Q3 2026.
Inputs: Quarter identifier and target raw directory (data/raw/).
Outputs: Verified raw quarterly archive path under data/raw/.
Depends on: prism.contracts, prism.data.logging_utils
Done when: One quarter can be located/fetched idempotently and verified before filtering.
"""
