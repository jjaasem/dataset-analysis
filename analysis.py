# Analysis of the Automobile dataset (cars from 1985)
import pandas as pd

# ---------- 1. Load the data ----------
# In this file, "?" means the value is missing
df = pd.read_csv("data/automobile.csv", na_values="?")

print("First 5 rows:")
print(df.head())
print("\nRows and columns:", df.shape)
print("\nColumn types:")
print(df.dtypes)
print("\nMissing values:")
print(df.isna().sum())
