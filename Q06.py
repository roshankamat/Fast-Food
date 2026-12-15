# Q06. Which food items contain the highest amount of sugar, and how many calories do those
# items contain?

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

leaders = df[df["sugar"] == df["sugar"].max()]
print(leaders[["restaurant", "item", "sugar", "calories"]].to_string(index=False))
