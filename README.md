# Network & Traffic Anomaly Analyzer

A modular Python pipeline built on the **UNSW-NB15** dataset to analyze network traffic flows and detect potential anomalies, including high-rate traffic bursts, unusually high byte volume transfers, and rare network services.

## Project Objective

Modern network traffic contains large volumes of benign background flows alongside occasional irregular or suspicious patterns. This project provides a clean, reproducible workflow to load network flow records, normalize fields, apply rule-based/statistical anomaly checks, export flagged records, and generate visual summaries.

## Pipeline Architecture

The project separates responsibilities across modular scripts coordinated by `main.py`:

* **`main.py`** — Orchestrates the end-to-end workflow: loads and prepares data, runs anomaly detection, saves alert tables, and generates charts.
* **`src/loader.py`** — Handles dataset loading from `data/`, data cleaning, missing/invalid value handling, and normalization/preparation for analysis.
* **`src/detector.py`** — Evaluates network flows against anomaly rules and marks suspicious traffic records along with the reason(s) each record was flagged.
* **`src/visualizer.py`** — Produces summary visualizations and exports flagged records to `output/anomaly_alerts.csv`.
* **`requirements.txt`** — Lists required Python packages for reproducing the environment.

## Anomaly Detection Logic

The analyzer flags records that exhibit unusual network behavior across key traffic dimensions:

* **High-Rate Traffic Bursts:** Identifies flows with unusually high packet/traffic rates (such as extreme upper-percentile traffic rates) that may indicate scanning, flooding, or bursty transfers.
* **High Byte Volume Flows:** Flags connections transferring disproportionately large byte volumes compared to typical traffic.
* **Rare Network Services:** Highlights traffic involving uncommon or low-frequency service labels that appear rarely across the dataset.

*(Note: Review `src/detector.py` and update exact percentile cutoffs, service frequency thresholds, or feature names here so the documentation matches your implementation.)*

## Folder Structure

```text
network-anomaly-analyzer/
|-- data/               # UNSW-NB15 dataset CSV files (excluded via .gitignore)
|-- src/
|   |-- loader.py       # Data loading, cleaning, and normalization
|   |-- detector.py     # Anomaly detection rules and flagging
|   `-- visualizer.py   # Alert export and chart generation
|-- output/             # Generated CSV alerts and PNG plots (excluded via .gitignore)
|-- main.py             # End-to-end execution entry point
`-- requirements.txt    # Python package dependencies