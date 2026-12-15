# Q05. Which restaurant has the highest average amount of total fat, and which restaurant has
# the lowest?

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

fat = df.groupby("restaurant")["total_fat"].mean()
print("Highest average total fat (g)")
print(fat[fat == fat.max()].round(2).to_string())
print("Lowest average total fat (g)")
print(fat[fat == fat.min()].round(2).to_string())
