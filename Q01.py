# Q01. Which restaurant has the highest number of food items in the dataset?

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

counts = df.groupby("restaurant")["item"].nunique()
print(counts[counts == counts.max()].rename("Distinct food items").to_string())
