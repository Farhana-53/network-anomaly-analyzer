# Network & Traffic Anomaly Analyzer

A Python-based network traffic analysis pipeline built on the **UNSW-NB15** dataset to identify high-rate traffic bursts, unusually high byte volume flows, and rare network services.

## Project Structure

```text
network-anomaly-analyzer/
├── data/               # UNSW-NB15 dataset CSV files
├── src/
│   ├── loader.py       # Data loading, cleaning, and normalization
│   ├── detector.py     # Anomaly detection logic
│   └── visualizer.py   # Charts and flagged alert export
├── output/             # Generated plots and anomaly_alerts.csv
├── main.py             # End-to-end pipeline runner
└── requirements.txt    # Python dependencies