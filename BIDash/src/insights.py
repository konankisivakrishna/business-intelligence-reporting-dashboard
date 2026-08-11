"""
insights.py
Generates plain-language business insights dynamically from the
currently filtered dataset. Nothing here is a hard-coded conclusion --
every sentence is built from an aggregation computed on `df`.
"""

import pandas as pd
from src import analysis


def generate_insights(df: pd.DataFrame) -> list:
    """Return a list of insight strings computed from the filtered data."""
    if df.empty or len(df) < 2:
        return ["Not enough data in the current filter selection to generate insights."]

    insights = []

    region_df = analysis.by_region(df)
    if not region_df.empty:
        best_region = region_df.iloc[0]
        worst_region = region_df.iloc[-1]
        insights.append(
            f"**{best_region['Region']}** is the top-performing region with "
            f"${best_region['Sales']:,.0f} in sales, while **{worst_region['Region']}** "
            f"trails with ${worst_region['Sales']:,.0f}."
        )

    cat_df = analysis.by_category(df)
    if not cat_df.empty:
        top_sales_cat = cat_df.sort_values("Sales", ascending=False).iloc[0]
        top_profit_cat = cat_df.sort_values("Profit", ascending=False).iloc[0]
        insights.append(
            f"**{top_sales_cat['Category']}** generates the highest sales "
            f"(${top_sales_cat['Sales']:,.0f}), while **{top_profit_cat['Category']}** "
            f"delivers the highest profit (${top_profit_cat['Profit']:,.0f})."
        )

    subcat_df = analysis.by_subcategory(df)
    if not subcat_df.empty:
        best_subcat = subcat_df.sort_values("Profit", ascending=False).iloc[0]
        worst_subcat = subcat_df.sort_values("Profit", ascending=True).iloc[0]
        insights.append(
            f"**{best_subcat['Sub-Category']}** is the most profitable sub-category "
            f"(${best_subcat['Profit']:,.0f} profit). "
            + (f"**{worst_subcat['Sub-Category']}** is currently operating at a loss "
               f"(${worst_subcat['Profit']:,.0f})." if worst_subcat["Profit"] < 0 else
               f"**{worst_subcat['Sub-Category']}** has the thinnest profit at "
               f"${worst_subcat['Profit']:,.0f}.")
        )

    top_cust = analysis.top_customers(df, n=1)
    if not top_cust.empty:
        c = top_cust.iloc[0]
        insights.append(
            f"**{c['Customer Name']}** is the top customer by sales, contributing "
            f"${c['Sales']:,.0f} across {int(c['Orders'])} order(s)."
        )

    top_prod = analysis.top_products(df, n=1)
    if not top_prod.empty:
        p = top_prod.iloc[0]
        insights.append(
            f"**{p['Product Name']}** is the best-selling product, with ${p['Sales']:,.0f} "
            f"in total sales."
        )

    trend = analysis.sales_trend(df)
    if len(trend) >= 2:
        first_half = trend.iloc[:len(trend)//2]["Sales"].mean()
        second_half = trend.iloc[len(trend)//2:]["Sales"].mean()
        if first_half > 0:
            change_pct = (second_half - first_half) / first_half * 100
            direction = "increased" if change_pct >= 0 else "decreased"
            insights.append(
                f"Average monthly sales have **{direction} by {abs(change_pct):.1f}%** "
                f"comparing the earlier period to the more recent period in the selected range."
            )

    profit_trend = trend
    if len(profit_trend) >= 2:
        pf_first = profit_trend.iloc[:len(profit_trend)//2]["Profit"].mean()
        pf_second = profit_trend.iloc[len(profit_trend)//2:]["Profit"].mean()
        if pf_first != 0:
            change_pct = (pf_second - pf_first) / abs(pf_first) * 100
            direction = "improved" if change_pct >= 0 else "declined"
            insights.append(
                f"Average monthly profit has **{direction} by {abs(change_pct):.1f}%** "
                f"over the same comparison window."
            )

    avg_discount = df["Discount"].mean() * 100
    insights.append(f"The average discount applied across selected orders is **{avg_discount:.1f}%**.")

    return insights
