# Q02. Which food items have the highest number of calories? Find the top 10 items.

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

columns = ["restaurant", "item", "calories"]
print(df.nlargest(10, "calories")[columns].to_string(index=False))
