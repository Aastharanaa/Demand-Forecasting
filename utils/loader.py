from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


@st.cache_data
def load_dashboard_data():
    """Load business dashboard dataset."""
    return pd.read_csv(DATA_DIR / "dashboard_data.csv")


@st.cache_data
def load_forecast_data():
    """Load forecast evaluation dataset."""
    return pd.read_csv(DATA_DIR / "forecast_results.csv")