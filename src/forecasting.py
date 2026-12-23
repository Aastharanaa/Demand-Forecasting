import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

import joblib
from pathlib import Path



def prepare_forecasting_data(df_new):

    df = df_new.copy()


    # Date features

    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Week"] = df["Date"].dt.isocalendar().week.astype(int)


    # Sort for time features

    df = df.sort_values(
        ["Store","Dept","Date"]
    )


    # Lag features

    df["Lag_1"] = (
        df.groupby(["Store","Dept"])
        ["Weekly_Sales"]
        .shift(1)
    )


    df["Lag_4"] = (
        df.groupby(["Store","Dept"])
        ["Weekly_Sales"]
        .shift(4)
    )


    # Rolling average

    df["Rolling_4"] = (
        df.groupby(["Store","Dept"])
        ["Weekly_Sales"]
        .shift(1)
        .rolling(4)
        .mean()
    )


    df = df.dropna()


    return df




def train_forecasting_model(df):


    features = [

        "Store",
        "Dept",
        "IsHoliday",
        "Temperature",
        "Fuel_Price",
        "CPI",
        "Unemployment",
        "Size",
        "Year",
        "Month",
        "Week",
        "Lag_1",
        "Lag_4",
        "Rolling_4"

    ]


    X = df[features]

    y = df["Weekly_Sales"]


    X_train,X_test,y_train,y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )


    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )


    model.fit(
        X_train,
        y_train
    )


    predictions = model.predict(
        X_test
    )


    metrics = {

        "MAE":mean_absolute_error(
            y_test,
            predictions
        ),

        "RMSE":np.sqrt(
            mean_squared_error(
                y_test,
                predictions
            )
        ),

        "R2":r2_score(
            y_test,
            predictions
        )

    }


    return model, metrics, X_test, y_test, predictions




def save_model(model):

    path = Path("models")

    path.mkdir(
        exist_ok=True
    )


    joblib.dump(
        model,
        path/"demand_forecast_model.pkl"
    )


    return "Model saved successfully"

def load_model():

    return joblib.load(
        Path("models") / "demand_forecast_model.pkl"
    )