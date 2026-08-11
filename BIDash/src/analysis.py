"""
analysis.py
KPI calculations and business analysis functions used across the
dashboard. Every function takes a (filtered) dataframe and returns
values computed live from that data -- nothing is hard-coded.
"""

import pandas as pd


def calculate_kpis(df: pd.DataFrame) -> dict:
    """Core KPI cards shown on the Dashboard Overview page."""
    if df.empty:
        return {
            "total_sales": 0, "total_profit": 0, "total_orders": 0,
            "avg_order_value": 0, "profit_margin": 0, "health_score": 0,
        }

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    avg_order_value = total_sales / total_orders if total_orders else 0
    profit_margin = (total_profit / total_sales * 100) if total_sales else 0

    # Business Health Score: a simple 0-100 composite of profit margin,
    # order volume trend, and discount discipline -- fully derived from data.
    margin_score = max(0, min(100, profit_margin * 4))          # 25% margin -> 100
    discount_score = max(0, 100 - (df["Discount"].mean() * 200))  # lower avg discount -> higher score
    trend_score = _trend_score(df)
    health_score = round((margin_score * 0.5) + (discount_score * 0.25) + (trend_score * 0.25), 1)

    return {
        "total_sales": round(total_sales, 2),
        "total_profit": round(total_profit, 2),
        "total_orders": total_orders,
        "avg_order_value": round(avg_order_value, 2),
        "profit_margin": round(profit_margin, 2),
        "health_score": health_score,
    }


def _trend_score(df: pd.DataFrame) -> float:
    """Compares the most recent quarter of sales to the prior quarter."""
    monthly = df.groupby("Order Year-Month")["Sales"].sum().sort_index()
    if len(monthly) < 2:
        return 50.0
    half = max(1, len(monthly) // 2)
    recent = monthly.iloc[-half:].mean()
    prior = monthly.iloc[:-half].mean()
    if prior == 0:
        return 50.0
    growth = (recent - prior) / prior
    return max(0, min(100, 50 + growth * 100))


def sales_trend(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("Order Year-Month")
              .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique"))
              .reset_index()
              .sort_values("Order Year-Month"))


def by_category(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("Category")
              .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Quantity=("Quantity", "sum"))
              .reset_index()
              .sort_values("Sales", ascending=False))


def by_subcategory(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby(["Category", "Sub-Category"])
              .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Quantity=("Quantity", "sum"))
              .reset_index()
              .sort_values("Sales", ascending=False))


def by_region(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("Region")
              .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique"))
              .reset_index()
              .sort_values("Sales", ascending=False))


def by_ship_mode(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("Ship Mode")
              .agg(Sales=("Sales", "sum"), Orders=("Order ID", "nunique"))
              .reset_index()
              .sort_values("Sales", ascending=False))


def by_segment(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("Segment")
              .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique"))
              .reset_index()
              .sort_values("Sales", ascending=False))


def top_customers(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (df.groupby("Customer Name")
              .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique"))
              .reset_index()
              .sort_values("Sales", ascending=False)
              .head(n))


def top_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (df.groupby("Product Name")
              .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Quantity=("Quantity", "sum"))
              .reset_index()
              .sort_values("Sales", ascending=False)
              .head(n))


def bottom_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (df.groupby("Product Name")
              .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Quantity=("Quantity", "sum"))
              .reset_index()
              .sort_values("Profit", ascending=True)
              .head(n))
