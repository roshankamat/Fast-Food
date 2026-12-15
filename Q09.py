# Q09. Can you identify the 10 least healthy food items by creating a Health Risk Score using
# calories, total fat, saturated fat, trans fat, cholesterol, and sodium?

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

metrics = ["calories", "total_fat", "sat_fat", "trans_fat", "cholesterol", "sodium"]
items = df.dropna(subset=metrics).copy()
items["Health Risk Score"] = 100 * items[metrics].rank(pct=True).mean(axis=1)
columns = ["restaurant", "item"] + metrics + ["Health Risk Score"]
print("Score: average of six equally weighted percentiles across items.")
print("Higher values raise the score for all six measures.")
print(items.nlargest(10, "Health Risk Score")[columns].round(2).to_string(index=False))
