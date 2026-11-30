from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "perfume_dataset.parquet"


def load_dataset():
    return pd.read_parquet(DATA_PATH)