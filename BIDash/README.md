# 📊 Business Intelligence Reporting Dashboard

An interactive Business Intelligence dashboard built with **Python and Streamlit** that transforms raw retail sales data into actionable business insights — KPIs, trends, customer/product analysis, and regional performance — with live filtering and CSV/Excel export.

Internship Project · **iScalePro Pvt. Ltd.** · Business Intelligence Domain

---

## 📖 Project Overview

Retail businesses generate large volumes of transactional data but often lack an accessible way to turn it into decisions. This project builds a complete, end-to-end BI reporting pipeline — from raw data ingestion through cleaning, analysis, and an interactive dashboard — so that sales, profit, customer, product, and regional performance can be explored and understood without writing a single line of code.

## ❓ Problem Statement

Retail sales data is typically scattered across order-level records that are difficult to interpret in raw form. Decision-makers need a fast, visual, and filterable way to answer questions like: Which region is underperforming? Which products drive profit vs. just volume? Is the business trending up or down? This dashboard answers those questions dynamically from the underlying data.

## 🎯 Objectives

- Build a clean, reproducible data pipeline (load → clean → analyze)
- Calculate core business KPIs dynamically from the dataset
- Provide interactive filters (Region, Category, Segment, Date) that update the entire dashboard
- Surface automatically generated, data-driven business insights
- Allow filtered data export to CSV and Excel
- Deploy the dashboard publicly on Streamlit Community Cloud

## ✨ Features

- 4-section interactive Streamlit dashboard
- Dynamic KPI cards (Total Sales, Total Profit, Total Orders, Avg Order Value, Business Health Score)
- Fully working sidebar filters (Region, Category, Segment, Order Date range)
- Interactive Plotly visualizations throughout
- Auto-generated, data-driven business insights (no hard-coded conclusions)
- CSV and Excel export of the currently filtered dataset (Excel includes a Summary sheet)
- Modular, GitHub-ready, deployment-ready codebase

## 🗂️ Dashboard Sections

| Section | Description |
|---|---|
| **Dashboard Overview** | KPI cards, sales/profit trend, category and regional snapshot, insights |
| **Sales Analysis** | Sales trend, category/sub-category breakdown, shipping mode, sales-vs-profit scatter |
| **Customer & Product Analysis** | Top customers, top/bottom products, segment analysis |
| **Regional Performance** | Regional sales/profit/orders, best & worst region, geographic comparison |

## 🛠️ Technologies

- **Language:** Python
- **Libraries:** Pandas, NumPy, Plotly, Streamlit, OpenPyXL
- **Development:** VS Code, Git, GitHub
- **Deployment:** Streamlit Community Cloud

## 🗃️ Dataset

A Superstore-style retail transactions dataset (5,000 order line-items after cleaning) with fields: Order ID, Order Date, Ship Date, Ship Mode, Customer ID/Name, Segment, Country/City/State/Postal Code, Region, Product ID, Category, Sub-Category, Product Name, Sales, Quantity, Discount, Profit.

- `data/raw_dataset.csv` — as originally collected (includes realistic duplicates, missing ship-mode/postal-code values, and inconsistent casing)
- `data/cleaned_dataset.csv` — output of the preprocessing pipeline, used by the dashboard

All KPIs, charts, and insights in the report, presentation, and app are computed directly from this dataset — nothing is hard-coded.

## 📁 Project Structure

```
Business-Intelligence-Reporting-Dashboard/
│
├── app.py                     # Main Streamlit application
├── run.py                     # Optional launcher (streamlit run app.py)
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── raw_dataset.csv
│   └── cleaned_dataset.csv
│
├── src/
│   ├── data_loader.py         # Load raw/cleaned datasets
│   ├── preprocessing.py       # Cleaning pipeline
│   ├── analysis.py            # KPI & aggregation logic
│   ├── charts.py              # Plotly chart builders
│   ├── insights.py            # Dynamic insight generation
│   └── exporter.py            # CSV / Excel export
│
├── Images/                    # Dashboard screenshots (see note below)
├── documentation/             # Technical report + supporting figures
├── presentation/              # Project presentation (PPTX)
└── scripts/                   # One-time data/figure generation utilities
    ├── generate_dataset.py    # Regenerates data/raw_dataset.csv
    └── generate_figures.py    # Regenerates documentation/figures/*.png
```

## 💻 Installation

```bash
git clone https://github.com/pavansunil75/Business-Intelligence-Reporting-Dashboard.git
cd Business-Intelligence-Reporting-Dashboard
pip install -r requirements.txt
```

## ▶️ Running the Project

```bash
streamlit run app.py
```
or
```bash
python run.py
```

The app opens automatically at `http://localhost:8501`.

## 🖼️ Screenshots

> **Note on screenshots:** The chart figures embedded in the technical report and presentation (`documentation/figures/`) are generated directly from the real, cleaned dataset using the same analysis logic as the app, so every number matches what the live dashboard will show. Literal screen captures of the running Streamlit UI (sidebar, KPI cards, navigation chrome) should be taken from your own local run or the deployed app and placed in `Images/` using the filenames below, since they require an interactive browser session:

- `Images/Dashboard overview - 1.png` / `- 2.png`
- `Images/Sales Analysis - 1.png` / `- 2.png`
- `Images/Customer & Products DB sample - 1.png` / `- 2.png`
- `Images/Regional Performance Sample -1.png` / `- 2.png`
- `Images/CSV download option.png`

## 🔗 GitHub

Repository: https://github.com/pavansunil75/Business-Intelligence-Reporting-Dashboard

## ☁️ Deployment

Deployed on **Streamlit Community Cloud**:
https://business-intelligence-reporting-dashboard-ttbxgr7bzqltowekv4su.streamlit.app/

To deploy your own copy: push this repository to GitHub, then on [share.streamlit.io](https://share.streamlit.io) point a new app at `app.py` on the `main` branch.

## 🔮 Future Scope

- Add authentication for multi-user, role-based dashboards
- Connect to a live database (e.g., PostgreSQL) instead of static CSV
- Add forecasting (e.g., sales prediction) using time-series models
- Add automated PDF report generation from the dashboard

## ⚠️ Limitations

- Uses a static dataset rather than a live data feed
- Business Health Score is a simplified composite metric, not an industry-standard KPI
- No user authentication / access control in the current version

## 👤 Project Information

- **Student:** Siva krishna konanki
- **Department:** Artificial Intelligence and Data Science
- **Degree:** B.Tech — Artificial Intelligence and Data Science
- **College:** Prathyusha Engineering College
- **Academic Year:** 2026–2027
- **Organization:** iScalePro Pvt. Ltd.
- **Internship Duration:** 56 Days (15/06/2026 – 09/08/2026)

## ✅ Conclusion

This project delivers a fully functional, modular Business Intelligence dashboard that turns raw retail transaction data into clear, interactive, and exportable business insights — built and deployable end-to-end with Python and Streamlit.
