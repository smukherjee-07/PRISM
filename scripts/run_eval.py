"""
Owner: Soumallaya
Purpose: Thin CLI runner to evaluate saved predictions and record metrics (no business logic).
To do: Load saved predictions, run evaluation metrics (Precision, Recall, PR AUC, False Alarm Rate), and append a row to outputs/results.csv (created at runtime).
OPEN: Alert threshold; exact dates for train, validation, and test.
Inputs: Saved predictions file from outputs/ and validation/test split configuration.
Outputs: Appends an evaluation row to outputs/results.csv (created at runtime).
Depends on: prism.contracts, prism.evaluation.evaluate
Done when: Running against saved predictions computes all required metrics and appends a valid row matching results_sample.csv columns to outputs/results.csv.
"""
