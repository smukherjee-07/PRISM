"""
Owner: Soumallaya
Purpose: Thin CLI runner to split, train, save a model, predictions, and SHAP output (no business logic).
To do: Accept --model CLI argument. Logistic Regression is the first target model. Run chronological split, preprocessing, training, artifact saving, predictions export, and SHAP explanation generation.
OPEN: Exact dates for train, validation, and test; alert threshold.
Inputs: Processed feature table from data/processed/ and --model flag.
Outputs: Trained model artifact, predictions file, and SHAP outputs saved under outputs/.
Depends on: prism.contracts, prism.models.split, prism.models.preprocess, prism.models.logistic_regression, prism.models.random_forest, prism.models.xgboost_model, prism.models.lstm, prism.models.explain
Done when: Running with --model logistic_regression executes end-to-end and writes model, predictions, and SHAP outputs to outputs/.
"""
