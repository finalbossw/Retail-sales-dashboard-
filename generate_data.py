from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1800
dates = pd.date_range("2024-01-01", "2025-12-31", periods=n)
regions = ["North", "South", "East", "West"]
categories = ["Electronics", "Home", "Clothing", "Sports", "Beauty"]
products = {
    "Electronics": ["Headphones", "Keyboard", "Monitor", "Mouse"],
    "Home": ["Lamp", "Chair", "Cookware", "Storage Box"],
    "Clothing": ["T-shirt", "Jeans", "Jacket", "Sneakers"],
    "Sports": ["Yoga Mat", "Dumbbells", "Water Bottle", "Backpack"],
    "Beauty": ["Cleanser", "Moisturizer", "Sunscreen", "Shampoo"],
}
category = rng.choice(categories, n)
product = [rng.choice(products[c]) for c in category]
units = rng.integers(1, 8, n)
price = rng.uniform(8, 250, n).round(2)
discount = rng.choice([0, .05, .10, .15, .20], n, p=[.45,.15,.20,.12,.08])
cost = price * rng.uniform(.42, .78, n)
df = pd.DataFrame({
    "order_id": [f"ORD-{i:05d}" for i in range(1,n+1)],
    "order_date": dates,
    "region": rng.choice(regions, n),
    "category": category,
    "product": product,
    "units": units,
    "unit_price": price,
    "discount": discount,
    "unit_cost": cost.round(2),
})
df["revenue"] = (df.units * df.unit_price * (1-df.discount)).round(2)
df["profit"] = (df.units * (df.unit_price * (1-df.discount)-df.unit_cost)).round(2)
Path("data").mkdir(exist_ok=True)
df.to_csv("data/sales.csv", index=False)
print("Created data/sales.csv")
