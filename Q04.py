# Q04. Which restaurant offers food items with the highest average protein content?

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

protein = df.groupby("restaurant")["protein"].mean()
print(protein[protein == protein.max()].rename("Highest average protein (g)").round(2).to_string())
