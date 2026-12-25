# Analysis of the Automobile dataset (cars from 1985)
import numpy as np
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

# ---------- 2. Clean the data ----------
# price: I study the price, so I remove cars that have no price
df = df.dropna(subset=["price"])

# normalized-losses: many are missing, so I fill them to keep the cars
# I use the median (middle value) because very big values do not change it much
losses_median = df["normalized-losses"].median()
df["normalized-losses"] = df["normalized-losses"].fillna(losses_median)

# horsepower: only 2 are missing, so I fill them with the middle value
hp_median = df["horsepower"].median()
df["horsepower"] = df["horsepower"].fillna(hp_median)

# peak-rpm: only 2 are missing, so I do the same
rpm_median = df["peak-rpm"].median()
df["peak-rpm"] = df["peak-rpm"].fillna(rpm_median)

# num-of-doors: the 2 cars are sedans, and most sedans have four doors
df["num-of-doors"] = df["num-of-doors"].fillna("four")

# bore and stroke: these are piston sizes
# These 4 cars have engines without pistons, so I use 0
df["bore"] = df["bore"].fillna(0)
df["stroke"] = df["stroke"].fillna(0)

# Number the rows from 0 again, because some rows were removed
df = df.reset_index(drop=True)

print("\nMissing values after cleaning:")
print(df.isna().sum())
print("\nRows and columns after cleaning:", df.shape)

# ---------- 3. Select and filter ----------
# loc uses names, and row 4 is included
print("\nUsing loc:")
print(df.loc[0:4, ["make", "horsepower", "price"]])

# iloc uses positions, and row 5 is not included
print("\nUsing iloc:")
print(df.iloc[0:5, 2:5])

# Cars that are cheap AND strong
cheap = df["price"] < 10000
strong = df["horsepower"] > 100
cheap_and_strong = df[cheap & strong]
print("\nCheap and strong cars:", len(cheap_and_strong))
print(cheap_and_strong[["make", "horsepower", "price"]])

# ---------- 4. New column, sort and group ----------
# New column: the price of each 1 horsepower
df["price-per-hp"] = df["price"] / df["horsepower"]

# Sort from the highest price to the lowest
sorted_cars = df.sort_values("price", ascending=False)
print("\nTop 5 most expensive cars:")
print(sorted_cars[["make", "horsepower", "price", "price-per-hp"]].head())

# Average price and number of cars for each brand
brands = df.groupby("make")["price"].agg(["mean", "count"])
print("\nPrice for each brand:")
print(brands.sort_values("mean", ascending=False))

# ---------- 5. NumPy ----------
# Change the price column to a NumPy array
prices = df["price"].to_numpy()

print("\nAverage price:", prices.mean())
print("Highest price:", prices.max())

# argmax gives the position of the highest price
position = prices.argmax()
print("Position of the highest price:", position)
print("Brand of this car:", df["make"].iloc[position])

# Pandas divides by n - 1 and NumPy divides by n (n = number of cars)
# So the Pandas number is a little bigger
print("\nStandard deviation from NumPy:", prices.std())
print("Standard deviation from Pandas:", df["price"].std())

# If the price is more than 20000 write "expensive", if not write "affordable"
df["price-label"] = np.where(prices > 20000, "expensive", "affordable")
print("\nNumber of cars in each group:")
print(df["price-label"].value_counts())

# Normalize: how far is each price from the average?
# 0 = average, positive = above average, negative = below average
normalized = (prices - prices.mean()) / prices.std()
print("\nFirst 5 normalized prices:", normalized[:5])
print("Highest normalized price:", normalized.max())
