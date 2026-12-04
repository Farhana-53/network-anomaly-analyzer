import pandas as pd


def detect_anomalies(df: pd.DataFrame) -> pd.DataFrame:
  """Detect high-rate traffic bursts, high byte volume, and unusual services."""
  result = df.copy()
  reasons = [[] for _ in range(len(result))]

  if "rate" in result.columns:
    rate_threshold = result["rate"].quantile(0.99)
    burst_mask = result["rate"] >= rate_threshold
    for idx in result.index[burst_mask]:
      reasons[idx].append("HIGH_TRAFFIC_BURST")

  if {"sbytes", "dbytes"}.issubset(result.columns):
    total_bytes = result["sbytes"] + result["dbytes"]
    byte_threshold = total_bytes.quantile(0.99)
    volume_mask = total_bytes >= byte_threshold
    for idx in result.index[volume_mask]:
      reasons[idx].append("HIGH_BYTE_VOLUME")

  if "service" in result.columns:
    service_counts = result["service"].value_counts(normalize=True)
    rare_services = set(service_counts[service_counts < 0.005].index)
    rare_services.discard("-")
    rare_services.discard("unknown")
    service_mask = result["service"].isin(rare_services)
    for idx in result.index[service_mask]:
      reasons[idx].append("UNUSUAL_SERVICE")

  result["anomaly_reasons"] = [", ".join(r) if r else "NORMAL" for r in reasons]
  result["anomaly_count"] = [len(r) for r in reasons]
  result["is_anomaly"] = result["anomaly_count"] > 0

  return result


if __name__ == "__main__":
  from loader import load_unsw_dataset

  df = load_unsw_dataset("data/UNSW_NB15_testing-set.csv")
  flagged = detect_anomalies(df)
  print("Total rows:", len(flagged))
  print("Total anomalies detected:", flagged["is_anomaly"].sum())
  print("\nTop reasons breakdown:")
  print(flagged["anomaly_reasons"].value_counts().head(10))