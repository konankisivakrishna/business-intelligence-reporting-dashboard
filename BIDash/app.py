"""
app.py
Business Intelligence Reporting Dashboard
Main Streamlit application entry point.

Run with:  streamlit run app.py
"""

import streamlit as st
import pandas as pd

from src import data_loader, analysis, charts, insights, exporter

# ---------------------------------------------------------------------------
# Page configuration & theme
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Business Intelligence Reporting Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
    <style>
    .main { background-color: #F7FAFC; }
    .stMetric {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 12px;
    }
    h1, h2, h3 { color: #0B2545; }
    section[data-testid="stSidebar"] {
        background-color: #0B2545;
    }
    section[data-testid="stSidebar"] * { color: #FFFFFF; }
    </style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Load data
# ---------------------------------------------------------------------------
df = data_loader.load_cleaned_data()

# ---------------------------------------------------------------------------
# Sidebar — navigation + filters
# ---------------------------------------------------------------------------
st.sidebar.title("📊 BI Dashboard")
page = st.sidebar.radio(
    "Navigate",
    ["Dashboard Overview", "Sales Analysis", "Customer & Product Analysis", "Regional Performance"],
)

st.sidebar.markdown("---")
st.sidebar.subheader("Filters")

regions = sorted(df["Region"].dropna().unique())
categories = sorted(df["Category"].dropna().unique())
segments = sorted(df["Segment"].dropna().unique())

sel_regions = st.sidebar.multiselect("Region", regions, default=regions)
sel_categories = st.sidebar.multiselect("Category", categories, default=categories)
sel_segments = st.sidebar.multiselect("Segment", segments, default=segments)

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()
date_range = st.sidebar.date_input("Order Date Range", value=(min_date, max_date),
                                    min_value=min_date, max_value=max_date)

# ---------------------------------------------------------------------------
# Apply filters
# ---------------------------------------------------------------------------
filtered = df[
    df["Region"].isin(sel_regions) &
    df["Category"].isin(sel_categories) &
    df["Segment"].isin(sel_segments)
]

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_d, end_d = date_range
    filtered = filtered[
        (filtered["Order Date"].dt.date >= start_d) & (filtered["Order Date"].dt.date <= end_d)
    ]

st.sidebar.markdown("---")
st.sidebar.caption(f"Showing **{len(filtered):,}** of {len(df):,} order lines")

if filtered.empty:
    st.warning("No data matches the selected filters. Please broaden your filter selection.")
    st.stop()

# ---------------------------------------------------------------------------
# Reusable export widgets (used at bottom of every page)
# ---------------------------------------------------------------------------
def render_export_section(export_df: pd.DataFrame):
    st.markdown("### 📥 Export Filtered Data")
    c1, c2 = st.columns(2)
    with c1:
        st.download_button(
            "⬇️ Download as CSV",
            data=exporter.to_csv_bytes(export_df),
            file_name="filtered_sales_data.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with c2:
        st.download_button(
            "⬇️ Download as Excel",
            data=exporter.to_excel_bytes(export_df),
            file_name="filtered_sales_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )


def render_insights_section(section_df: pd.DataFrame):
    st.markdown("### 💡 Business Insights")
    for line in insights.generate_insights(section_df):
        st.markdown(f"- {line}")


# ---------------------------------------------------------------------------
# PAGE 1 — Dashboard Overview
# ---------------------------------------------------------------------------
if page == "Dashboard Overview":
    st.title("📊 Business Intelligence Reporting Dashboard")
    st.caption("Retail Sales Performance — iScalePro Pvt. Ltd. Internship Project")

    kpis = analysis.calculate_kpis(filtered)
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Total Sales", f"${kpis['total_sales']:,.0f}")
    k2.metric("Total Profit", f"${kpis['total_profit']:,.0f}")
    k3.metric("Total Orders", f"{kpis['total_orders']:,}")
    k4.metric("Avg Order Value", f"${kpis['avg_order_value']:,.2f}")
    k5.metric("Business Health Score", f"{kpis['health_score']}/100")

    st.markdown("---")
    trend = analysis.sales_trend(filtered)
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(charts.sales_trend_chart(trend), use_container_width=True)
    with c2:
        st.plotly_chart(charts.profit_trend_chart(trend), use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.plotly_chart(charts.category_bar_chart(analysis.by_category(filtered)), use_container_width=True)
    with c4:
        st.plotly_chart(charts.region_bar_chart(analysis.by_region(filtered)), use_container_width=True)

    render_insights_section(filtered)
    st.markdown("---")
    render_export_section(filtered)

# ---------------------------------------------------------------------------
# PAGE 2 — Sales Analysis
# ---------------------------------------------------------------------------
elif page == "Sales Analysis":
    st.title("📈 Sales Analysis")

    trend = analysis.sales_trend(filtered)
    st.plotly_chart(charts.sales_trend_chart(trend), use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(charts.category_bar_chart(analysis.by_category(filtered), "Sales"), use_container_width=True)
    with c2:
        st.plotly_chart(charts.category_bar_chart(analysis.by_category(filtered), "Profit"), use_container_width=True)

    st.plotly_chart(charts.subcategory_bar_chart(analysis.by_subcategory(filtered), "Sales"), use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.plotly_chart(charts.ship_mode_chart(analysis.by_ship_mode(filtered)), use_container_width=True)
    with c4:
        st.plotly_chart(charts.quantity_chart(analysis.by_category(filtered)), use_container_width=True)

    st.plotly_chart(charts.sales_profit_scatter(analysis.by_subcategory(filtered)), use_container_width=True)

    render_insights_section(filtered)
    st.markdown("---")
    render_export_section(filtered)

# ---------------------------------------------------------------------------
# PAGE 3 — Customer & Product Analysis
# ---------------------------------------------------------------------------
elif page == "Customer & Product Analysis":
    st.title("👥 Customer & Product Analysis")

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(charts.top_n_bar_chart(analysis.top_customers(filtered, 10),
                         "Customer Name", "Sales", "Top 10 Customers by Sales"), use_container_width=True)
    with c2:
        st.plotly_chart(charts.top_n_bar_chart(analysis.top_products(filtered, 10),
                         "Product Name", "Sales", "Top 10 Products by Sales"), use_container_width=True)

    st.plotly_chart(charts.top_n_bar_chart(analysis.bottom_products(filtered, 10),
                     "Product Name", "Profit", "Bottom 10 Products by Profit"), use_container_width=True)

    st.plotly_chart(charts.segment_chart(analysis.by_segment(filtered)), use_container_width=True)

    st.markdown("#### Top Customers — Detail")
    st.dataframe(analysis.top_customers(filtered, 10), use_container_width=True, hide_index=True)

    st.markdown("#### Top Products — Detail")
    st.dataframe(analysis.top_products(filtered, 10), use_container_width=True, hide_index=True)

    render_insights_section(filtered)
    st.markdown("---")
    render_export_section(filtered)

# ---------------------------------------------------------------------------
# PAGE 4 — Regional Performance
# ---------------------------------------------------------------------------
elif page == "Regional Performance":
    st.title("🌍 Regional Performance")

    region_df = analysis.by_region(filtered)
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(charts.region_bar_chart(region_df, "Sales"), use_container_width=True)
    with c2:
        st.plotly_chart(charts.region_pie_chart(region_df, "Sales"), use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.plotly_chart(charts.region_bar_chart(region_df, "Profit"), use_container_width=True)
    with c4:
        st.plotly_chart(charts.region_bar_chart(region_df, "Orders"), use_container_width=True)

    best = region_df.sort_values("Sales", ascending=False).iloc[0]
    worst = region_df.sort_values("Sales", ascending=False).iloc[-1]
    st.success(f"🏆 Best-performing region: **{best['Region']}** — ${best['Sales']:,.0f} in sales")
    st.warning(f"⚠️ Lowest-performing region: **{worst['Region']}** — ${worst['Sales']:,.0f} in sales")

    st.markdown("#### Regional Summary Table")
    st.dataframe(region_df, use_container_width=True, hide_index=True)

    render_insights_section(filtered)
    st.markdown("---")
    render_export_section(filtered)

st.markdown("---")
st.caption("Business Intelligence Reporting Dashboard | Internship Project | iScalePro Pvt. Ltd. | "
           "Developed by Siva krishna konanki")
