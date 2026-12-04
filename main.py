from pathlib import Path
from src.detector import detect_anomalies
from src.loader import load_unsw_dataset
from src.visualizer import generate_visualizations_and_report


def run_pipeline(
    dataset_path: str | Path = "data/UNSW_NB15_testing-set.csv",
) -> None:
  df = load_unsw_dataset(dataset_path)
  analyzed_df = detect_anomalies(df)
  generate_visualizations_and_report(analyzed_df)

  total_flows = len(analyzed_df)
  total_anomalies = int(analyzed_df["is_anomaly"].sum())
  anomaly_rate = (total_anomalies / total_flows) * 100 if total_flows else 0.0

  print(f"Total flows analyzed: {total_flows}")
  print(f"Anomalous flows flagged: {total_anomalies} ({anomaly_rate:.2f}%)")
  print("Outputs written to: output/")


if __name__ == "__main__":
  run_pipeline()