# PRISM

**Predictive Reliability and Infrastructure Status Monitor**

Spot drives likely to fail and cloud services that are down, from one dashboard.

## What it will do

| Layer | Goal |
| :--- | :--- |
| **Drive failure prediction** | Estimate whether a Seagate ST12000NM0008 drive will fail within 30 days, using Backblaze data, and explain each alert with SHAP |
| **Live outage radar** | Show the public status of AWS, Google Cloud, GitHub and Cloudflare, with cached fallback |

## How it works

```mermaid
flowchart LR
  A[Backblaze data] --> B[ETL] --> C[Features] --> D[Models] --> E[Predictions] --> H[Streamlit dashboard]
  F[Cloud status feeds] --> G[Fetch and cache] --> H
```

**Models:** Logistic Regression, Random Forest, XGBoost and an LSTM.

**Evaluation:** chronological splits with a 30-day gap, measured by Precision, Recall, PR AUC and False Alarm Rate.

## Stack

Python 3.11+, scikit-learn, XGBoost, PyTorch, SHAP and Streamlit.

## Team 90

| Member | Role |
| :--- | :--- |
| Soumallaya Mukherjee (Lead) | ML, evaluation and integration |
| Aryan Chirag | Data engineering |
| Anway Basu | EDA and feature engineering |
| Ansh Tiwari | Experiment tracking and documentation |
| Rudraksha Gaharwar | Dashboard and status feeds |
| Subhradip Roy | Testing and validation |


## Contributing

Work on a branch and open a pull request. No direct pushes to `main`, and no datasets or trained models in Git.

Setup steps will be in [`docs/setup_guide.md`](docs/setup_guide.md).
