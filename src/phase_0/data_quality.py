from src.utils.loader import load_dataset

df = load_dataset()

print("\n" + "=" * 50)
print("TOP 10 BRANDS")
print("=" * 50)

print(
    df["brand_name"]
    .value_counts()
    .head(10)
)

print("\n" + "=" * 50)
print("RELEASE YEAR")
print("=" * 50)

print(
    df["release_year"]
    .describe()
)

print("\n" + "=" * 50)
print("RATINGS")
print("=" * 50)

print(
    df["rating"]
    .describe()
)

print("\n" + "=" * 50)
print("TOP NOTES TYPE")
print("=" * 50)

print(type(df["top_notes"].iloc[0]))

print("\nExample:")
print(df["top_notes"].iloc[0])

print("\n" + "=" * 50)
print("MAIN ACCORDS TYPE")
print("=" * 50)

print(type(df["main_accords"].iloc[0]))

print("\nExample:")
print(df["main_accords"].iloc[0])

##python -m src.phase_0.data_quality