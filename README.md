# Automobile Dataset Analysis

In this project I analyze cars from 1985 using Pandas and NumPy.

## Dataset

- Name: Automobile
- Source: https://archive.ics.uci.edu/dataset/10/automobile
- Size: 205 rows and 26 columns

I added the column names to the file. A `?` in the file means a missing value.

## How to run

```
git clone https://github.com/jjaasem/dataset-analysis.git
cd dataset-analysis
python -m pip install pandas numpy
python analysis.py
```

## Findings

After cleaning the data, I had 201 cars, and the average price was about $13,207.
Jaguar had the highest average price and Chevrolet had the lowest.
The most expensive car was a Mercedes-Benz that costs $45,400.
Only 25 cars cost more than $20,000.
Toyota had the most cars in the data, with 32 cars.

**Limitation:** some brands have only a few cars. For example, Jaguar has 3 cars, so its average price may not be accurate.
