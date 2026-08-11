"""
preprocessing.py
Cleans and prepares the raw retail sales dataset for analysis:
- handles missing values
- removes duplicate order lines
- converts date fields
- corrects data types
- standardizes categorical text fields
"""

import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the raw dataframe, ready for analysis."""
    data = df.copy()

    # 1. Remove exact duplicate rows
    data = data.drop_duplicates()

    # 2. Standardize text/categorical fields (strip whitespace, fix casing)
    text_cols = ["Ship Mode", "Segment", "Region", "Category",
                 "Sub-Category", "City", "State", "Country",
                 "Customer Name", "Product Name"]
    for col in text_cols:
        if col in data.columns:
            data[col] = data[col].astype(str).str.strip()
            data[col] = data[col].replace({"nan": pd.NA, "": pd.NA})

    # Title-case fields that arrived in inconsistent case (e.g. "CONSUMER")
    for col in ["Segment", "Region", "Category", "Sub-Category"]:
        if col in data.columns:
            data[col] = data[col].str.title()

    # 3. Fill missing categorical values sensibly instead of dropping rows
    if "Ship Mode" in data.columns:
        data["Ship Mode"] = data["Ship Mode"].fillna("Standard Class")

    # 4. Convert date fields
    for col in ["Order Date", "Ship Date"]:
        if col in data.columns:
            data[col] = pd.to_datetime(data[col], errors="coerce")

    # Drop rows where the order date could not be parsed at all
    data = data.dropna(subset=["Order Date"])

    # 5. Correct numeric types
    numeric_cols = ["Sales", "Quantity", "Discount", "Profit", "Postal Code"]
    for col in numeric_cols:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    # Postal Code missing values are not critical for analysis -> fill with 0
    if "Postal Code" in data.columns:
        data["Postal Code"] = data["Postal Code"].fillna(0).astype(int)

    # Sales/Profit/Quantity/Discount must exist to be usable -> drop if missing
    data = data.dropna(subset=["Sales", "Quantity", "Profit"])

    # 6. Remove logically invalid rows (non-positive quantity or sales)
    data = data[(data["Quantity"] > 0) & (data["Sales"] > 0)]

    # 7. Derived helper columns used throughout the app
    data["Order Year"] = data["Order Date"].dt.year
    data["Order Month"] = data["Order Date"].dt.to_period("M").astype(str)
    data["Order Year-Month"] = data["Order Date"].dt.to_period("M").dt.to_timestamp()
    data["Profit Margin"] = (data["Profit"] / data["Sales"]).round(4)

    data = data.reset_index(drop=True)
    return data


if __name__ == "__main__":
    # Allows running: python src/preprocessing.py to regenerate cleaned_dataset.csv
    import os
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw = pd.read_csv(os.path.join(base, "data", "raw_dataset.csv"))
    cleaned = clean_data(raw)
    cleaned.to_csv(os.path.join(base, "data", "cleaned_dataset.csv"), index=False)
    print(f"Raw rows: {len(raw)} -> Cleaned rows: {len(cleaned)}")
    print(f"Duplicates removed: {len(raw) - len(raw.drop_duplicates())}")
    print(f"Missing values before cleaning:\n{raw.isna().sum()[raw.isna().sum() > 0]}")
