"""
Owner: Soumallaya
Purpose: Prepare model inputs including feature selection, scaling, class imbalance handling, and LSTM sequences.
To do: Select contracted predictor columns; fit scalers on training split only; configure class imbalance handling; build sequence tensors for LSTM.
Inputs: Train, validation, and test splits.
Outputs: Transformed tabular feature matrices and sequential inputs for PyTorch LSTM.
Depends on: prism.contracts
Done when: Scalers are fit strictly on train data and both tabular and sequence pipelines produce leak-free inputs.
"""
