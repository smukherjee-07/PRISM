"""
Owner: Soumallaya
Purpose: Evaluate model predictions on a consistent test period using Precision, Recall, PR AUC, and False Alarm Rate.
To do: Select alert threshold on validation split only; compute metrics on the shared test period for all models; format output row matching samples/results_sample.csv.
OPEN: Alert threshold.
OPEN: Exact dates for train, validation, and test.
Inputs: Predictions and ground-truth fail_30d labels for validation and test splits.
Outputs: Structured evaluation metrics dictionary/row for outputs/results.csv.
Depends on: prism.contracts
Done when: All models are scored identically with threshold tuned strictly on validation and metrics match results_sample.csv columns.
"""
