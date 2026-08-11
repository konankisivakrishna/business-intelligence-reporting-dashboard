"""
generate_dataset.py
Generates a realistic Superstore-style retail sales dataset for the
Business Intelligence Reporting Dashboard project.

This script is a one-time data preparation utility (not part of the
Streamlit app). It is included so the dataset's origin is transparent
and reproducible.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

N = 5000  # number of order line-items

# ---- Reference lists -------------------------------------------------
regions_states_cities = {
    "West": {
        "California": ["Los Angeles", "San Francisco", "San Diego", "Sacramento"],
        "Washington": ["Seattle", "Spokane"],
        "Oregon": ["Portland", "Eugene"],
        "Arizona": ["Phoenix", "Tucson"],
    },
    "East": {
        "New York": ["New York City", "Buffalo", "Albany"],
        "Pennsylvania": ["Philadelphia", "Pittsburgh"],
        "Massachusetts": ["Boston", "Worcester"],
        "New Jersey": ["Newark", "Jersey City"],
    },
    "Central": {
        "Texas": ["Houston", "Dallas", "Austin", "San Antonio"],
        "Illinois": ["Chicago", "Springfield"],
        "Ohio": ["Columbus", "Cleveland"],
        "Michigan": ["Detroit", "Grand Rapids"],
    },
    "South": {
        "Florida": ["Miami", "Orlando", "Tampa"],
        "Georgia": ["Atlanta", "Savannah"],
        "North Carolina": ["Charlotte", "Raleigh"],
        "Tennessee": ["Nashville", "Memphis"],
    },
}

segments = ["Consumer", "Corporate", "Home Office"]
ship_modes = ["Standard Class", "Second Class", "First Class", "Same Day"]

categories = {
    "Furniture": {
        "Bookcases": (110, 420),
        "Chairs": (90, 500),
        "Tables": (150, 950),
        "Furnishings": (20, 180),
    },
    "Office Supplies": {
        "Storage": (25, 260),
        "Binders": (5, 90),
        "Paper": (3, 40),
        "Art": (4, 60),
        "Labels": (2, 25),
        "Envelopes": (4, 50),
        "Fasteners": (2, 20),
        "Supplies": (10, 150),
    },
    "Technology": {
        "Phones": (60, 950),
        "Machines": (200, 2800),
        "Accessories": (15, 320),
        "Copiers": (400, 4200),
    },
}

product_adjectives = ["Executive", "Deluxe", "Standard", "Premium", "Classic",
                       "Contemporary", "Eco-Friendly", "Compact", "Professional", "Basic"]
product_nouns = {
    "Bookcases": "Bookcase", "Chairs": "Chair", "Tables": "Table", "Furnishings": "Decor Item",
    "Storage": "Storage Bin", "Binders": "Binder", "Paper": "Paper Ream", "Art": "Art Supply Set",
    "Labels": "Label Pack", "Envelopes": "Envelope Pack", "Fasteners": "Fastener Pack",
    "Supplies": "Office Supply Kit", "Phones": "Smartphone", "Machines": "Fax Machine",
    "Accessories": "Tech Accessory", "Copiers": "Copier",
}

first_names = ["James", "Mary", "Robert", "Patricia", "John", "Jennifer", "Michael", "Linda",
               "David", "Elizabeth", "William", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
               "Thomas", "Sarah", "Charles", "Karen", "Daniel", "Nancy", "Matthew", "Lisa",
               "Anthony", "Betty", "Mark", "Margaret", "Paul", "Sandra"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
              "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
              "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White"]

# ---- Build customer pool ----------------------------------------------
n_customers = 400
customers = []
for i in range(n_customers):
    fn = np.random.choice(first_names)
    ln = np.random.choice(last_names)
    customers.append({
        "Customer ID": f"CU-{10000+i}",
        "Customer Name": f"{fn} {ln}",
        "Segment": np.random.choice(segments, p=[0.55, 0.30, 0.15]),
    })
customers_df = pd.DataFrame(customers)

# ---- Build product pool ------------------------------------------------
products = []
pid = 1
for cat, subcats in categories.items():
    for subcat, (lo, hi) in subcats.items():
        n_products = np.random.randint(8, 14)
        for _ in range(n_products):
            adj = np.random.choice(product_adjectives)
            noun = product_nouns[subcat]
            products.append({
                "Product ID": f"PR-{1000+pid}",
                "Category": cat,
                "Sub-Category": subcat,
                "Product Name": f"{adj} {noun}",
                "price_lo": lo,
                "price_hi": hi,
            })
            pid += 1
products_df = pd.DataFrame(products)

# ---- Generate order line items -----------------------------------------
start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 12, 31)
date_range_days = (end_date - start_date).days

rows = []
for i in range(N):
    order_date = start_date + timedelta(days=int(np.random.randint(0, date_range_days)))
    ship_mode = np.random.choice(ship_modes, p=[0.60, 0.18, 0.17, 0.05])
    ship_lag = {"Standard Class": np.random.randint(4, 7),
                "Second Class": np.random.randint(2, 4),
                "First Class": np.random.randint(1, 3),
                "Same Day": 0}[ship_mode]
    ship_date = order_date + timedelta(days=int(ship_lag))

    region = np.random.choice(list(regions_states_cities.keys()), p=[0.28, 0.26, 0.24, 0.22])
    state = np.random.choice(list(regions_states_cities[region].keys()))
    city = np.random.choice(regions_states_cities[region][state])

    cust = customers_df.sample(1).iloc[0]
    prod = products_df.sample(1).iloc[0]

    quantity = int(np.random.randint(1, 14))
    unit_price = round(np.random.uniform(prod["price_lo"], prod["price_hi"]), 2)
    discount = float(np.random.choice([0, 0, 0, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5],
                                       p=[0.35, 0.1, 0.1, 0.15, 0.1, 0.08, 0.06, 0.04, 0.02]))
    sales = round(unit_price * quantity * (1 - discount), 2)

    # profit margin varies by category, occasionally negative on heavy-discount furniture
    base_margin = {"Technology": 0.22, "Office Supplies": 0.18, "Furniture": 0.12}[prod["Category"]]
    margin_noise = np.random.normal(0, 0.08)
    margin = base_margin + margin_noise - (discount * 0.6)
    profit = round(sales * margin, 2)

    rows.append({
        "Order ID": f"ORD-{2023000 + i}",
        "Order Date": order_date.strftime("%Y-%m-%d"),
        "Ship Date": ship_date.strftime("%Y-%m-%d"),
        "Ship Mode": ship_mode,
        "Customer ID": cust["Customer ID"],
        "Customer Name": cust["Customer Name"],
        "Segment": cust["Segment"],
        "Country": "United States",
        "City": city,
        "State": state,
        "Postal Code": int(np.random.randint(10000, 99999)),
        "Region": region,
        "Product ID": prod["Product ID"],
        "Category": prod["Category"],
        "Sub-Category": prod["Sub-Category"],
        "Product Name": prod["Product Name"],
        "Sales": sales,
        "Quantity": quantity,
        "Discount": discount,
        "Profit": profit,
    })

df = pd.DataFrame(rows)

# ---- Inject a small amount of realistic messiness (for the cleaning step) ----
messy = df.copy()
dup_rows = messy.sample(25, random_state=1)
messy = pd.concat([messy, dup_rows], ignore_index=True)

missing_idx = messy.sample(15, random_state=2).index
messy.loc[missing_idx, "Postal Code"] = np.nan

blank_idx = messy.sample(10, random_state=3).index
messy.loc[blank_idx, "Ship Mode"] = ""

case_idx = messy.sample(20, random_state=4).index
messy.loc[case_idx, "Segment"] = messy.loc[case_idx, "Segment"].str.upper()

messy = messy.sample(frac=1, random_state=7).reset_index(drop=True)

messy.to_csv("../data/raw_dataset.csv", index=False)
print(f"raw_dataset.csv written: {messy.shape[0]} rows, {messy.shape[1]} columns")
print(messy.head(3).to_string())
