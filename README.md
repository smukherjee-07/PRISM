# PRISM

Predictive Reliability and Infrastructure Status Monitor — Team 90, Project Exhibition 2.

## Overview

- TODO: Write short project summary covering Layer 1 (drive failure prediction for Seagate `ST12000NM0008`, Backblaze Q4 2025–Q3 2026, SMART 5, 187, 188, 197, 198, 30-day horizon) and Layer 2 (public status feeds from AWS, Google Cloud, GitHub, and Cloudflare).
- TODO: Add Python 3.11+ requirement and fixed project rules (chronological splits with 30-day gaps, backward-only rolling features, cross-quarter drive history, censoring rule, file-based module contracts, no committed datasets or trained models).

## Architecture / Layers

- TODO: Link to `docs/architecture.md`.
- Layer 1: ETL, feature engineering (`fail_30d`, rolling SMART features), models (Logistic Regression, Random Forest, XGBoost, PyTorch LSTM), SHAP explanations, evaluation (Precision, Recall, PR AUC, False Alarm Rate).
- Layer 2: Status feed fetchers (JSON, RSS, Atom) with timeouts, error handling, and cached snapshot fallback under `data/snapshots/` (created at runtime).
- UI: Streamlit app with two tabs (`Risk Replay` and `Live Status Radar`).

## Setup

- TODO: Link to `docs/setup_guide.md`.

## Folder Map

- `scripts/` — thin CLI runners
- `src/prism/` — core package (`data`, `features`, `models`, `evaluation`, `feeds`, `contracts.py`)
- `app/` — Streamlit dashboard
- `data/` — runtime data folders (ignored by Git except `.gitkeep`)
- `outputs/` — runtime model outputs and `results.csv` (ignored by Git except `.gitkeep`)
- `samples/` — fake interface sample files
- `notebooks/` — EDA and correlation notebooks
- `experiments/` — experiment log, summary, and comparison script
- `tests/` — test suite and test report template
- `docs/` — setup, architecture, and model versions documentation

## Team

- Soumallaya (Lead): Architecture, contracts, models, SHAP, splits, evaluation, integration, PR approval
- Aryan Chirag: Data engineering and ETL
- Anway Basu: EDA, `fail_30d`, rolling features
- Ansh Tiwari: Experiment tracking, result analysis, documentation (low end laptop)
- Rudraksha Gaharwar: Dashboard and live feeds (low end laptop)
- Subhradip Roy: Testing, validation, test reports

## Workflow

- TODO: Document PR workflow (no direct changes to `main`).
- Owner: Ansh Tiwari writes, Soumallaya approves.
