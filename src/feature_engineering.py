import pandas as pd
from sklearn.preprocessing import MinMaxScaler


def feature_engineering(final_df):

    df = final_df.copy()


    # Handle missing markdown values

    markdown_cols = [
        "MarkDown1",
        "MarkDown2",
        "MarkDown3",
        "MarkDown4",
        "MarkDown5"
    ]


    for col in markdown_cols:

        if col in df.columns:

            df[col] = df[col].fillna(
                df[col].median()
            )


    # Normalize sales

    scaler = MinMaxScaler()

    if "Weekly_Sales" in df.columns:

        df["Weekly_Sales_normalized"] = (
            scaler.fit_transform(
                df[["Weekly_Sales"]]
            )
        )


        df["Sales_sqrt"] = (
            df["Weekly_Sales_normalized"]
            .apply(lambda x: x ** 0.5)
        )


    return df