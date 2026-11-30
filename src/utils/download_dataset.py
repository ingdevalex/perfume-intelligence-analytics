from pathlib import Path
import pandas as pd

OUTPUT_FILE = Path(
    "data/raw/perfume_dataset.parquet"
)

print("Descargando dataset...")

df = pd.read_parquet(
    "hf://datasets/junyeong-nero/perfume-dataset/data.parquet"
)

print(f"Registros encontrados: {len(df):,}")

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_parquet(
    OUTPUT_FILE,
    index=False
)

print(f"Dataset guardado en: {OUTPUT_FILE}")