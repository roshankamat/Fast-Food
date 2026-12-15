# Q08. Which restaurant offers the best combination of low calories and high protein? Use the
# available nutritional information to support your answer.

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

items = df.dropna(subset=["protein"])
summary = items.groupby("restaurant").agg(
    Items=("item", "size"), Average_calories=("calories", "mean"), Average_protein=("protein", "mean")
)
summary["Protein per 100 calories (g)"] = 100 * summary["Average_protein"] / summary["Average_calories"]
print("Best balance means the most protein per 100 calories across items with known protein.")
print(summary.nlargest(1, "Protein per 100 calories (g)", keep="all").round(2).to_string())
