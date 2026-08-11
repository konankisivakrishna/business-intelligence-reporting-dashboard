"""
charts.py
All Plotly chart-building functions for the dashboard. Kept separate
from app.py so the UI layer stays thin and charts are reusable/testable.
"""

import plotly.express as px
import plotly.graph_objects as go

PRIMARY_BLUE = "#1F4E8C"
ACCENT_BLUE = "#3E7CB1"
LIGHT_BLUE = "#A7C7E7"
PALETTE = ["#1F4E8C", "#3E7CB1", "#6FA8DC", "#A7C7E7", "#0B2545", "#8DA9C4"]


def sales_trend_chart(trend_df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=trend_df["Order Year-Month"], y=trend_df["Sales"],
                              mode="lines+markers", name="Sales",
                              line=dict(color=PRIMARY_BLUE, width=3)))
    fig.update_layout(title="Sales Trend Over Time", xaxis_title="Month", yaxis_title="Sales ($)",
                       template="plotly_white", height=380)
    return fig


def profit_trend_chart(trend_df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=trend_df["Order Year-Month"], y=trend_df["Profit"],
                              mode="lines+markers", name="Profit",
                              line=dict(color=ACCENT_BLUE, width=3)))
    fig.update_layout(title="Profit Trend Over Time", xaxis_title="Month", yaxis_title="Profit ($)",
                       template="plotly_white", height=380)
    return fig


def category_bar_chart(cat_df, value_col="Sales"):
    fig = px.bar(cat_df, x="Category", y=value_col, color="Category",
                 color_discrete_sequence=PALETTE, text_auto=".2s")
    fig.update_layout(title=f"{value_col} by Category", template="plotly_white",
                       showlegend=False, height=380)
    return fig


def subcategory_bar_chart(subcat_df, value_col="Sales"):
    fig = px.bar(subcat_df.sort_values(value_col), x=value_col, y="Sub-Category",
                 color="Category", orientation="h", color_discrete_sequence=PALETTE)
    fig.update_layout(title=f"{value_col} by Sub-Category", template="plotly_white", height=500)
    return fig


def region_bar_chart(region_df, value_col="Sales"):
    fig = px.bar(region_df, x="Region", y=value_col, color="Region",
                 color_discrete_sequence=PALETTE, text_auto=".2s")
    fig.update_layout(title=f"{value_col} by Region", template="plotly_white",
                       showlegend=False, height=380)
    return fig


def region_pie_chart(region_df, value_col="Sales"):
    fig = px.pie(region_df, names="Region", values=value_col, hole=0.45,
                 color_discrete_sequence=PALETTE)
    fig.update_layout(title=f"{value_col} Share by Region", template="plotly_white", height=380)
    return fig


def ship_mode_chart(ship_df):
    fig = px.bar(ship_df, x="Ship Mode", y="Sales", color="Ship Mode",
                 color_discrete_sequence=PALETTE, text_auto=".2s")
    fig.update_layout(title="Sales by Shipping Mode", template="plotly_white",
                       showlegend=False, height=380)
    return fig


def segment_chart(segment_df):
    fig = px.bar(segment_df, x="Segment", y=["Sales", "Profit"], barmode="group",
                 color_discrete_sequence=[PRIMARY_BLUE, ACCENT_BLUE])
    fig.update_layout(title="Sales & Profit by Customer Segment", template="plotly_white", height=380)
    return fig


def top_n_bar_chart(df, x_col, y_col, title):
    fig = px.bar(df.sort_values(y_col), x=y_col, y=x_col, orientation="h",
                 color=y_col, color_continuous_scale=["#A7C7E7", "#1F4E8C"])
    fig.update_layout(title=title, template="plotly_white", height=420, coloraxis_showscale=False)
    return fig


def sales_profit_scatter(subcat_df):
    fig = px.scatter(subcat_df, x="Sales", y="Profit", size="Quantity", color="Category",
                      hover_name="Sub-Category", color_discrete_sequence=PALETTE)
    fig.update_layout(title="Sales vs Profit by Sub-Category", template="plotly_white", height=420)
    return fig


def quantity_chart(cat_df):
    fig = px.bar(cat_df, x="Category", y="Quantity", color="Category",
                 color_discrete_sequence=PALETTE, text_auto=True)
    fig.update_layout(title="Quantity Sold by Category", template="plotly_white",
                       showlegend=False, height=380)
    return fig
