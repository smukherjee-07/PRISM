"""
Owner: Soumallaya
Purpose: Generate SHAP summary and per-drive feature explanations.
To do: Compute global SHAP summaries and per-drive top_features strings matching samples/predictions_sample.csv.
Inputs: Trained model artifact and evaluation/inference feature matrix.
Outputs: SHAP summary artifacts and per-drive explanation strings under outputs/.
Depends on: prism.contracts
Done when: Explanations can be produced for tabular models and attached cleanly to prediction rows.
"""
