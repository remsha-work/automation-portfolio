"""Creates a deliberately messy, made-up sales file."""
import random
import pandas as pd

random.seed(7)
cities = ["Mumbai", "mumbai ", "PUNE", "Pune", " Delhi", "delhi"]
products = ["Laptop", "Monitor", "Keyboard", "Mouse"]
rows = []
for i in range(1, 201):
    rows.append({
        "Order ID": f"ORD{i:04d}",
        "Order Date": f"{random.randint(1,28):02d}-{random.randint(1,6):02d}-2026",
        "City": random.choice(cities),
        "Product": random.choice(products),
        "Quantity": random.choice([1, 2, 3, 4, None]),
        "Unit Price": random.choice(["1200", "Rs 8,500", "45,000", "700"]),
    })
rows += random.sample(rows, 15)  # add duplicate orders
pd.DataFrame(rows).to_csv("messy_sales.csv", index=False)
