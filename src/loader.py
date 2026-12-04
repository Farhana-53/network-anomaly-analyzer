from pathlib import Path
import pandas as pd


def load_unsw_dataset(file_path: str | Path) -> pd.DataFrame:
  """Load and normalize the UNSW-NB15 CSV dataset."""
  path = Path(file_path)
  if not path.exists():
    raise FileNotFoundError(f"Dataset not found at: {path}")

  df = pd.read_csv(path)

  df.columns = [col.strip().lower() for col in df.columns]
  df = df.drop_duplicates().reset_index(drop=True)

  numeric_cols = df.select_dtypes(include=["number"]).columns
  df[numeric_cols] = df[numeric_cols].fillna(0)

  object_cols = df.select_dtypes(include=["object", "string"]).columns
  for col in object_cols:
    df[col] = (
        df[col].astype(str).str.strip().replace("", "unknown").fillna("unknown")
    )

  return df


if __name__ == "__main__":
  sample_path = Path("data/UNSW_NB15_testing-set.csv")
  data = load_unsw_dataset(sample_path)
  print(f"Loaded shape: {data.shape}")
  print("Columns:", list(data.columns[:15]))