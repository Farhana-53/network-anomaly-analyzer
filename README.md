# Network & Traffic Anomaly Analyzer

A modular Python pipeline built on the **UNSW-NB15** dataset to analyze network traffic flows and detect anomalous patterns, including high-rate traffic bursts, high byte volume transfers, and unusual network services.

## Project Objective

Modern network traffic contains large volumes of benign background flows alongside irregular or suspicious activity. This project provides a reproducible workflow to load and normalize UNSW-NB15 flow records, detect statistical and frequency-based anomalies, export flagged alerts, and generate visual summaries.

## Pipeline Architecture

The pipeline divides processing across focused modules coordinated by `main.py`:

* **`main.py`** — Runs the end-to-end workflow across loading, anomaly detection, alert export, and visualization.
* **`src/loader.py`** — Loads dataset files from `data/`, cleans records, and prepares features for analysis.
* **`src/detector.py`** — Applies anomaly rules to traffic flows and assigns `anomaly_reasons`, `anomaly_count`, and `is_anomaly` flags.
* **`src/visualizer.py`** — Generates summary charts and exports flagged anomalies to `output/anomaly_alerts.csv`.
* **`requirements.txt`** — Lists the Python dependencies required to run the project.

## Anomaly Detection Logic

`detect_anomalies()` in `src/detector.py` evaluates each flow across three checks:

* **High-Rate Traffic Bursts (`HIGH_TRAFFIC_BURST`):** Flags flows with `rate` greater than or equal to the 99th percentile (`quantile(0.99)`).
* **High Byte Volume Flows (`HIGH_BYTE_VOLUME`):** Flags flows where combined transferred bytes (`sbytes + dbytes`) are greater than or equal to the 99th percentile (`quantile(0.99)`).
* **Rare Network Services (`UNUSUAL_SERVICE`):** Flags flows using `service` values occurring in less than 0.5% (`< 0.005`) of records, excluding `"-"` and `"unknown"`.

Records that do not trigger any condition are labeled `"NORMAL"` in `anomaly_reasons` with `is_anomaly` set to `False`.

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

## Sample Run Summary (UNSW-NB15 Testing Set)

* **Total flows analyzed:** 175,341
* **Anomalous flows flagged:** 5,250 (2.99%)
* **Output directory:** `output/`