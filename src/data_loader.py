from pathlib import Path
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "raw"


def load_data():
    """
    Load all raw datasets and return cleaned merged DataFrames.
    """

    # -----------------------------
    # Read datasets
    # -----------------------------
    feature_df = pd.read_csv(DATA_DIR / "Features data set.csv")
    sales_df = pd.read_csv(DATA_DIR / "sales data-set.csv")
    store_df = pd.read_csv(DATA_DIR / "stores data-set.csv")

    # -----------------------------
    # Convert dates
    # -----------------------------
    feature_df["Date"] = pd.to_datetime(
        feature_df["Date"],
        format="mixed"
    )

    sales_df["Date"] = pd.to_datetime(
        sales_df["Date"],
        format="mixed"
    )

    # -----------------------------
    # Merge datasets
    # -----------------------------
    df = pd.merge(
        sales_df,
        feature_df,
        how="left",
        on=["Store", "Date", "IsHoliday"]
    )

    df_new = pd.merge(
        df,
        store_df,
        how="left",
        on="Store"
    )

    df_new = df_new.fillna(0)

    # -----------------------------
    # Retail dataframe
    # -----------------------------
    sale_store_df = sales_df.merge(
        store_df,
        on="Store",
        how="left"
    )

    retail_df = sale_store_df.merge(
        feature_df,
        on=["Store", "Date", "IsHoliday"],
        how="left"
    )

    final_df = retail_df.copy()

    # Convert date again for safety
    final_df["Date"] = pd.to_datetime(
        final_df["Date"],
        format="mixed"
    )

    return (
        feature_df,
        sales_df,
        store_df,
        df_new,
        final_df,
    )
    from src.data_loader import load_data

feature_df, sales_df, store_df, df_new, final_df = load_data()
