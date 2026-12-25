import pandas as pd
import numpy as np
import joblib
import requests
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from pathlib import Path
import matplotlib.pyplot as plt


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


    # Reduce data size for deployment
    if len(X) > 300000:

        sample_index = (
            X.sample(
                300000,
                random_state=42
            )
            .index
        )

        X = X.loc[sample_index]
        y = y.loc[sample_index]



    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )


    model = RandomForestRegressor(

        n_estimators=80,
        max_depth=25,
        min_samples_split=10,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1

    )


    model.fit(
        X_train,
        y_train
    )
    
    # ==========================
    # Save Trained Model
    # ==========================

    Path("models").mkdir(
        exist_ok=True
    )

    joblib.dump(
        model,
        "models/random_forest_model.pkl"
    )


    predictions = model.predict(
        X_test
    )


    # ==========================
    # Feature Importance Chart
    # ==========================

    importance = pd.DataFrame({

        "Feature": X_train.columns,

        "Importance": model.feature_importances_

    })


    importance = importance.sort_values(
        "Importance",
        ascending=False
    )


    # Create assets folder

    Path("assets").mkdir(
        exist_ok=True
    )


    plt.figure(
        figsize=(8,5)
    )


    plt.barh(

        importance["Feature"],

        importance["Importance"]

    )


    plt.gca().invert_yaxis()


    plt.title(
        "Feature Importance - Demand Forecasting"
    )


    plt.xlabel(
        "Importance Score"
    )


    plt.tight_layout()


    plt.savefig(
        "assets/feature_importance.png",
        dpi=300,
        bbox_inches="tight"
    )


    plt.close()



    metrics = {

        "MAE": mean_absolute_error(
            y_test,
            predictions
        ),


        "RMSE": np.sqrt(
            mean_squared_error(
                y_test,
                predictions
            )
        ),


        "R2": r2_score(
            y_test,
            predictions
        )

    }


    return (
        model,
        metrics,
        X_test,
        y_test,
        predictions
    )


def save_model(model):


    return "Model training completed successfully."

MODEL_URL = "https://huggingface.co/Aastharanaa/retail-demand-forecasting-model/resolve/main/random_forest_model.pkl"


@st.cache_resource(show_spinner="📈 Loading Forecasting Model...")
def load_model():

    model_dir = Path("models")
    model_dir.mkdir(exist_ok=True)

    model_path = model_dir / "random_forest_model.pkl"

    # Download only if the model doesn't exist locally
    if not model_path.exists():

        response = requests.get(MODEL_URL, stream=True)
        response.raise_for_status()

        with open(model_path, "wb") as file:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    file.write(chunk)

    model = joblib.load(model_path)

    return model