"""
generate_figures.py
Generates chart images computed from the actual cleaned dataset, used as
figures in the Technical Report and Project Presentation. These are
analytical chart exports (matplotlib), not literal screenshots of the
running Streamlit UI -- the README/report clearly label them as such.
"""

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src import analysis

PRIMARY = "#1F4E8C"
ACCENT = "#3E7CB1"
LIGHT = "#A7C7E7"
PALETTE = ["#1F4E8C", "#3E7CB1", "#6FA8DC", "#A7C7E7", "#0B2545", "#8DA9C4"]

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE_DIR, "documentation", "figures")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#CBD5E0",
    "axes.labelcolor": "#0B2545",
    "text.color": "#0B2545",
    "xtick.color": "#0B2545",
    "ytick.color": "#0B2545",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

df = pd.read_csv(os.path.join(BASE_DIR, "data", "cleaned_dataset.csv"), parse_dates=["Order Date", "Ship Date"])
df["Order Year-Month"] = pd.to_datetime(df["Order Year-Month"])


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("saved", name)


# 1. Sales trend
trend = analysis.sales_trend(df)
fig, ax = plt.subplots(figsize=(9, 4.2))
ax.plot(trend["Order Year-Month"], trend["Sales"], color=PRIMARY, linewidth=2.5, marker="o", markersize=3)
ax.set_title("Sales Trend Over Time", fontsize=13, fontweight="bold")
ax.set_ylabel("Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
ax.grid(alpha=0.25)
fig.autofmt_xdate()
save(fig, "01_sales_trend.png")

# 2. Profit trend
fig, ax = plt.subplots(figsize=(9, 4.2))
ax.plot(trend["Order Year-Month"], trend["Profit"], color=ACCENT, linewidth=2.5, marker="o", markersize=3)
ax.set_title("Profit Trend Over Time", fontsize=13, fontweight="bold")
ax.set_ylabel("Profit ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
ax.grid(alpha=0.25)
fig.autofmt_xdate()
save(fig, "02_profit_trend.png")

# 3. Category performance (sales & profit)
cat = analysis.by_category(df)
fig, ax = plt.subplots(figsize=(8, 4.2))
x = range(len(cat))
w = 0.35
ax.bar([i - w/2 for i in x], cat["Sales"], width=w, color=PRIMARY, label="Sales")
ax.bar([i + w/2 for i in x], cat["Profit"], width=w, color=ACCENT, label="Profit")
ax.set_xticks(list(x)); ax.set_xticklabels(cat["Category"])
ax.set_title("Sales & Profit by Category", fontsize=13, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:,.1f}M"))
ax.legend(); ax.grid(alpha=0.25, axis="y")
save(fig, "03_category_performance.png")

# 4. Sub-category sales (horizontal)
subcat = analysis.by_subcategory(df).sort_values("Sales")
fig, ax = plt.subplots(figsize=(8, 6))
colors = [PALETTE[i % len(PALETTE)] for i in range(len(subcat))]
ax.barh(subcat["Sub-Category"], subcat["Sales"], color=colors)
ax.set_title("Sales by Sub-Category", fontsize=13, fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
ax.grid(alpha=0.25, axis="x")
save(fig, "04_subcategory_sales.png")

# 5. Regional performance
reg = analysis.by_region(df)
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.bar(reg["Region"], reg["Sales"], color=PALETTE[:len(reg)])
ax.set_title("Sales by Region", fontsize=13, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:,.1f}M"))
ax.grid(alpha=0.25, axis="y")
save(fig, "05_regional_sales.png")

# 6. Regional pie
fig, ax = plt.subplots(figsize=(6, 5))
ax.pie(reg["Sales"], labels=reg["Region"], autopct="%1.1f%%", colors=PALETTE[:len(reg)],
       wedgeprops=dict(width=0.45))
ax.set_title("Sales Share by Region", fontsize=13, fontweight="bold")
save(fig, "06_regional_share.png")

# 7. Ship mode
ship = analysis.by_ship_mode(df)
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.bar(ship["Ship Mode"], ship["Sales"], color=PALETTE[:len(ship)])
ax.set_title("Sales by Shipping Mode", fontsize=13, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:,.1f}M"))
ax.grid(alpha=0.25, axis="y")
plt.xticks(rotation=15)
save(fig, "07_ship_mode.png")

# 8. Top customers
top_c = analysis.top_customers(df, 10).sort_values("Sales")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(top_c["Customer Name"], top_c["Sales"], color=PRIMARY)
ax.set_title("Top 10 Customers by Sales", fontsize=13, fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
ax.grid(alpha=0.25, axis="x")
save(fig, "08_top_customers.png")

# 9. Top products
top_p = analysis.top_products(df, 10).sort_values("Sales")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(top_p["Product Name"], top_p["Sales"], color=ACCENT)
ax.set_title("Top 10 Products by Sales", fontsize=13, fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K"))
ax.grid(alpha=0.25, axis="x")
save(fig, "09_top_products.png")

# 10. Segment sales/profit
seg = analysis.by_segment(df)
fig, ax = plt.subplots(figsize=(7, 4.2))
x = range(len(seg)); w = 0.35
ax.bar([i - w/2 for i in x], seg["Sales"], width=w, color=PRIMARY, label="Sales")
ax.bar([i + w/2 for i in x], seg["Profit"], width=w, color=ACCENT, label="Profit")
ax.set_xticks(list(x)); ax.set_xticklabels(seg["Segment"])
ax.set_title("Sales & Profit by Customer Segment", fontsize=13, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:,.1f}M"))
ax.legend(); ax.grid(alpha=0.25, axis="y")
save(fig, "10_segment_performance.png")

print("\nAll figures generated in", OUT)
