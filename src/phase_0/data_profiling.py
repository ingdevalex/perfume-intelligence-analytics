from src.utils.loader import load_dataset

df = load_dataset()

print("\n" + "=" * 50)
print("DATASET OVERVIEW")
print("=" * 50)

print(f"Rows    : {df.shape[0]:,}")
print(f"Columns : {df.shape[1]}")

print("\n" + "=" * 50)
print("COLUMN TYPES")
print("=" * 50)

print(df.dtypes)

print("\n" + "=" * 50)
print("NULL VALUES")
print("=" * 50)

nulls = df.isnull().sum()

for col, val in nulls.items():
    print(f"{col:<20} {val:>10,}")

print("\n" + "=" * 50)
print("RELEASE YEAR")
print("=" * 50)

print(
    f"Min year: {df['release_year'].min()}"
)

print(
    f"Max year: {df['release_year'].max()}"
)

print("\n" + "=" * 50)
print("UNIQUES")
print("=" * 50)

print(
    f"Brands: {df['brand_name'].nunique():,}"
)

print(
    f"Perfumes: {df['perfume_name'].nunique():,}"
)

print(
    f"Concentrations: {df['concentration'].nunique():,}"
)

print("\n" + "=" * 50)
print("RATINGS")
print("=" * 50)

print(
    f"Perfumes with rating: "
    f"{df['rating'].notna().sum():,}"
)

print(
    f"Perfumes without rating: "
    f"{df['rating'].isna().sum():,}"
)

##python -m src.phase_0.data_profiling