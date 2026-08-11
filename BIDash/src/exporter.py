"""
exporter.py
Provides CSV and Excel export of the currently filtered dataset,
including a summary sheet for the Excel workbook.
"""

import io
import pandas as pd
from src import analysis


def to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Return the filtered dataframe encoded as CSV bytes."""
    return df.to_csv(index=False).encode("utf-8")


def to_excel_bytes(df: pd.DataFrame) -> bytes:
    """
    Return an Excel workbook (bytes) with two sheets:
    - Filtered Data: the raw filtered rows
    - Summary: KPI and category/region summary computed from the same data
    """
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Filtered Data", index=False)

        kpis = analysis.calculate_kpis(df)
        summary_rows = [
            {"Metric": "Total Sales", "Value": kpis["total_sales"]},
            {"Metric": "Total Profit", "Value": kpis["total_profit"]},
            {"Metric": "Total Orders", "Value": kpis["total_orders"]},
            {"Metric": "Average Order Value", "Value": kpis["avg_order_value"]},
            {"Metric": "Profit Margin (%)", "Value": kpis["profit_margin"]},
            {"Metric": "Business Health Score", "Value": kpis["health_score"]},
        ]
        pd.DataFrame(summary_rows).to_excel(writer, sheet_name="Summary", index=False, startrow=0)

        cat_df = analysis.by_category(df)
        cat_df.to_excel(writer, sheet_name="Summary", index=False, startrow=len(summary_rows) + 3)

        region_df = analysis.by_region(df)
        region_df.to_excel(writer, sheet_name="Summary", index=False,
                            startrow=len(summary_rows) + len(cat_df) + 7)

    return buffer.getvalue()
