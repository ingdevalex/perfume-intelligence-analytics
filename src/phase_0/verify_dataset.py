from src.utils.loader import load_dataset

df = load_dataset()

print("\n=== DATASET LOADED SUCCESSFULLY ===")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

print("\nColumns:")
for col in df.columns:
    print(f"- {col}")


##python -m src.phase_0.verify_dataset
