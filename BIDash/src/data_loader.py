"""
data_loader.py
Handles loading of the raw and cleaned datasets for the
Business Intelligence Reporting Dashboard.
"""

import os
import pandas as pd
import streamlit as st

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_PATH = os.path.join(BASE_DIR, "data", "raw_dataset.csv")
CLEANED_PATH = os.path.join(BASE_DIR, "data", "cleaned_dataset.csv")


@st.cache_data(show_spinner=False)
def load_raw_data(path: str = RAW_PATH) -> pd.DataFrame:
    """Load the raw retail sales dataset exactly as collected."""
    df = pd.read_csv(path)
    return df


@st.cache_data(show_spinner=False)
def load_cleaned_data(path: str = CLEANED_PATH) -> pd.DataFrame:
    """
    Load the cleaned dataset for use in the dashboard.
    If the cleaned file does not yet exist, it is generated on the fly
    from the raw dataset using the preprocessing pipeline.
    """
    if not os.path.exists(path):
        from src.preprocessing import clean_data
        raw_df = load_raw_data()
        cleaned_df = clean_data(raw_df)
        cleaned_df.to_csv(path, index=False)
        return cleaned_df

    df = pd.read_csv(path, parse_dates=["Order Date", "Ship Date"])
    return df
