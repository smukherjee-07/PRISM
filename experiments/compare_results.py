"""
Owner: Ansh Tiwari
Purpose: Read provided evaluation results, check completeness, and generate lightweight comparison charts.
To do: Validate provided results CSV against samples/results_sample.csv schema; check for missing metrics/runs; save lightweight comparison plots to experiments/charts/.
Inputs: Provided results CSV (shared by lead via Drive; matching samples/results_sample.csv) or samples/results_sample.csv.
Outputs: Completeness report and lightweight chart images under experiments/charts/.
Depends on: prism.contracts
Done when: Script verifies completeness and generates charts on low-end hardware without importing training code.
"""
