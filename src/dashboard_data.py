import pandas as pd
from pathlib import Path


def get_dashboard_data():

    ROOT = Path(__file__).resolve().parent.parent

    DATA_DIR = ROOT / "data" / "raw"

    feature_df = pd.read_csv(DATA_DIR / "Features data set.csv")
    sales_df = pd.read_csv(DATA_DIR / "sales data-set.csv")
    store_df = pd.read_csv(DATA_DIR / "stores data-set.csv")


    # Date conversion
    feature_df["Date"] = pd.to_datetime(
        feature_df["Date"],
        format="mixed"
    )

    sales_df["Date"] = pd.to_datetime(
        sales_df["Date"],
        format="mixed"
    )


    # Merge datasets
    df = sales_df.merge(
        feature_df,
        how="left",
        on=["Store","Date","IsHoliday"]
    )


    df_new = df.merge(
        store_df,
        how="left",
        on="Store"
    )


    df_new = df_new.fillna(0)



    # ==========================
    # 1. SALES TREND
    # ==========================

    sales_trend = (
        df_new
        .groupby("Date",as_index=False)
        ["Weekly_Sales"]
        .sum()
    )



    # ==========================
    # 2. YEARLY SALES
    # ==========================

    yearly_sales = (
        df_new
        .groupby(df_new["Date"].dt.year)
        ["Weekly_Sales"]
        .sum()
        .div(1000000)
        .reset_index()
    )

    yearly_sales.columns=[
        "Year",
        "Sales_Million"
    ]



    # ==========================
    # 3. MONTHLY SALES
    # ==========================

    monthly_sales = (
        df_new
        .groupby(df_new["Date"].dt.month)
        ["Weekly_Sales"]
        .sum()
        .div(1000000)
        .reset_index()
    )


    monthly_sales.columns=[
        "Month",
        "Sales_Million"
    ]



    # ==========================
    # 4. STORE PERFORMANCE
    # ==========================

    store_sales = (
        df_new
        .groupby("Store",as_index=False)
        ["Weekly_Sales"]
        .sum()
    )

    store_sales["Sales_Million"] = (
        store_sales["Weekly_Sales"]/1000000
    )



    # ==========================
    # 5. STORE TYPE PERFORMANCE
    # ==========================

    type_sales = (
        df_new
        .groupby("Type",as_index=False)
        ["Weekly_Sales"]
        .sum()
    )

    type_sales["Sales_Million"] = (
        type_sales["Weekly_Sales"]/1000000
    )



    # ==========================
    # 6. DEPARTMENT PERFORMANCE
    # ==========================

    dept_sales = (
        df_new
        .groupby("Dept",as_index=False)
        ["Weekly_Sales"]
        .sum()
    )

    dept_sales["Sales_Million"] = (
        dept_sales["Weekly_Sales"]/1000000
    )



    # ==========================
    # 7. ECONOMIC FACTORS
    # ==========================

    economic_trend = (
        df_new
        .groupby("Date",as_index=False)
        .agg(
            {
            "CPI":"mean",
            "Temperature":"mean",
            "Fuel_Price":"mean",
            "Unemployment":"mean"
            }
        )
    )



    # ==========================
    # 8. HOLIDAY IMPACT
    # ==========================

    holiday_sales = (
        df_new
        .groupby("IsHoliday",as_index=False)
        ["Weekly_Sales"]
        .mean()
    )


    holiday_sales["Sales_Million"] = (
        holiday_sales["Weekly_Sales"]/1000000
    )



    return {

        "raw":df_new,

        "sales_trend":sales_trend,

        "yearly_sales":yearly_sales,

        "monthly_sales":monthly_sales,

        "store_sales":store_sales,

        "type_sales":type_sales,

        "dept_sales":dept_sales,

        "economic_trend":economic_trend,

        "holiday_sales":holiday_sales

    }
    
def get_cluster_visualization_data(df_new):

    import pandas as pd

    # Store level performance
    store_cluster = (
        df_new
        .groupby("Store")
        .agg(
            {
                "Weekly_Sales":"sum",
                "Temperature":"mean",
                "Fuel_Price":"mean",
                "CPI":"mean",
                "Unemployment":"mean",
                "Size":"first"
            }
        )
        .reset_index()
    )


    store_cluster["Sales_Million"] = (
        store_cluster["Weekly_Sales"]/1000000
    )


    # Department level performance
    dept_cluster = (
        df_new
        .groupby("Dept")
        ["Weekly_Sales"]
        .sum()
        .reset_index()
    )


    dept_cluster["Sales_Million"] = (
        dept_cluster["Weekly_Sales"]/1000000
    )


    return {
        "store_cluster":store_cluster,
        "dept_cluster":dept_cluster
    }
    
def get_forecast_visualization_data(X_test, y_test, predictions):

    import pandas as pd


    forecast_df = X_test.copy()

    forecast_df["Actual_Sales"] = y_test.values

    forecast_df["Predicted_Sales"] = predictions


    forecast_df["Error"] = (
        forecast_df["Actual_Sales"]
        -
        forecast_df["Predicted_Sales"]
    )


    store_forecast = (
        forecast_df
        .groupby("Store")
        [["Actual_Sales","Predicted_Sales"]]
        .sum()
        .reset_index()
    )


    return {
        "forecast_df": forecast_df,
        "store_forecast": store_forecast
    }