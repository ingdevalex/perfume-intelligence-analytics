
# src/phase_2/inspect_perfumers.py

from src.utils.loader import load_dataset

df = load_dataset()

print(type(df["perfumer"].iloc[0]))
print(df["perfumer"].iloc[0])

print(type(df["perfumer"].iloc[100]))
print(df["perfumer"].iloc[100])

print(type(df["perfumer"].iloc[1000]))
print(df["perfumer"].iloc[1000])