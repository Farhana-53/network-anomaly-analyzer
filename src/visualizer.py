from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def generate_visualizations_and_report(
    df: pd.DataFrame, output_dir: str | Path = "output"
) -> None:
  """Save anomaly charts and export flagged records to CSV."""
  out_path = Path(output_dir)
  out_path.mkdir(parents=True, exist_ok=True)

  sns.set_theme(style="whitegrid")

  # 1. Anomaly reasons bar chart
  reason_counts = df["anomaly_reasons"].value_counts().head(8)
  plt.figure(figsize=(10, 5))
  ax = sns.barplot(
      x=reason_counts.values,
      y=reason_counts.index,
      hue=reason_counts.index,
      palette="viridis",
      legend=False,
  )
  ax.set_title("Network Traffic Classification Breakdown (UNSW-NB15)")
  ax.set_xlabel("Number of Flows")
  ax.set_ylabel("Classification")
  plt.tight_layout()
  plt.savefig(out_path / "anomaly_reasons.png", dpi=150)
  plt.close()

  # 2. Traffic rate comparison (Normal vs Anomaly)
  if "rate" in df.columns:
    plt.figure(figsize=(8, 5))
    plot_df = df.copy()
    plot_df["status"] = plot_df["is_anomaly"].map(
        {True: "Anomalous", False: "Normal"}
    )
    # Clip extreme top 1% for readable visual comparison
    upper_cap = plot_df["rate"].quantile(0.99)
    plot_df["rate_clipped"] = plot_df["rate"].clip(upper=upper_cap)
    sns.boxplot(
        data=plot_df,
        x="status",
        y="rate_clipped",
        hue="status",
        palette=["#4C72B0", "#DD8452"],
        legend=False,
    )
    plt.title("Packet Rate Distribution: Normal vs. Anomalous Flows")
    plt.xlabel("Flow Status")
    plt.ylabel("Rate (capped at 99th percentile for clarity)")
    plt.tight_layout()
    plt.savefig(out_path / "traffic_rate_anomalies.png", dpi=150)
    plt.close()

  # 3. Export flagged anomalies to CSV
  flagged_df = df[df["is_anomaly"]]
  flagged_df.to_csv(out_path / "anomaly_alerts.csv", index=False)


if __name__ == "__main__":
  from detector import detect_anomalies
  from loader import load_unsw_dataset

  data = load_unsw_dataset("data/UNSW_NB15_testing-set.csv")
  analyzed = detect_anomalies(data)
  generate_visualizations_and_report(analyzed)
  print("Charts and anomaly_alerts.csv saved to output/")