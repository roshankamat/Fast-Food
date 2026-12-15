# Q10. Can you compare the nutritional profiles of all restaurants and determine which
# restaurant provides the healthiest overall menu? Create your own scoring system using
# calories, fat, sugar, sodium, fiber, protein, and vitamins, and justify your ranking?

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

lower_is_better = ["calories", "total_fat", "sugar", "sodium"]
higher_is_better = ["fiber", "protein", "vit_a", "vit_c"]
restaurants = df.groupby("restaurant")
means = restaurants[lower_is_better + higher_is_better].mean()

# Scale each restaurant mean from 0 to 1. Use the midpoint for unavailable values.
low = means.min()
spread = means.max() - low
scaled = (means - low) / spread.where(spread > 0)
scaled[lower_is_better] = 1 - scaled[lower_is_better]
scaled = scaled.fillna(0.5)
scaled["Vitamins"] = scaled[["vit_a", "vit_c"]].mean(axis=1)
factors = lower_is_better + ["fiber", "protein", "Vitamins"]
means["Menu score"] = 100 * scaled[factors].mean(axis=1)
means["Items"] = restaurants.size()
means["Vitamin A records"] = restaurants["vit_a"].count()
means["Vitamin C records"] = restaurants["vit_c"].count()

print("Seven equally weighted menu factors. Lower calories, fat, sugar, and sodium help.")
print("Higher fiber, protein, and vitamins help. Vitamins A and C share one factor.")
print("Means use available values. Missing or constant factors receive a neutral midpoint.")
print("Vitamin record counts show how much of each menu contributed to the vitamin means.")
print(means.sort_values("Menu score", ascending=False).round(2).to_string())
