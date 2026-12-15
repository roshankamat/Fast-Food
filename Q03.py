# Q03. What is the average calorie count of food items for each restaurant?

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

calories = df.groupby("restaurant")["calories"].mean().sort_values(ascending=False)
print(calories.rename("Average calories").round(2).to_string())
