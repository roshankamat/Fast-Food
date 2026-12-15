# Q07. How does the type of food item (salad or other) affect its average calories, fat,
# carbohydrates, and protein?

from pathlib import Path

import pandas as pd

dataset = Path(__file__).resolve().parents[1] / "fastfood.csv"
df = pd.read_csv(dataset)

names = df["item"]
salad_name = names.str.contains(r"\bsalad\b", case=False, na=False)
sandwich_or_flatbread = names.str.contains(r"\b(?:sandwich|flatbread)\b", case=False, na=False)
is_salad = salad_name & ~sandwich_or_flatbread
summary = df.assign(Type=is_salad.map({True: "Salad", False: "Other"})).groupby("Type").agg(
    Items=("item", "size"),
    Average_calories=("calories", "mean"),
    Average_fat=("total_fat", "mean"),
    Average_carbs=("total_carb", "mean"),
    Average_protein=("protein", "mean"),
)
print("The salad field only contains Other. Groups use item names containing 'salad',")
print("excluding sandwiches and flatbreads. This is a name-based comparison.")
print(summary.round(2).to_string())
