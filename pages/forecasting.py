import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

from src.dashboard_data import get_dashboard_data

from src.forecasting import (
    prepare_forecasting_data,
    load_model
)

from components.metric_cards import metric_card


@st.cache_data
def load_data():

    return get_dashboard_data()


@st.cache_resource
def get_model():

    return load_model()



def show():

    data = load_data()

    model = get_model()


    df = prepare_forecasting_data(
        data["raw"]
    )


    # Prepare test data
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


    # Use last portion for dashboard prediction

    X_test = X.tail(500)

    y_test = y.tail(500)


    predictions = model.predict(
        X_test
    )


    forecast_df = X_test.copy()

    forecast_df["Actual_Sales"] = (
        y_test.values
    )

    forecast_df["Predicted_Sales"] = (
        predictions
    )

    forecast_df["Error"] = (
        forecast_df["Actual_Sales"]
        -
        forecast_df["Predicted_Sales"]
    )


    st.markdown("""
    <h1 style="font-size:48px;font-weight:700;color:#F8FAFC;">
    📈 Demand Forecasting
    </h1>
    """, unsafe_allow_html=True)


    st.markdown(
        """
        <p style="font-size:20px;color:#CBD5E1;">
        Machine Learning based demand prediction analysis
        </p>
        """,
        unsafe_allow_html=True
    )


    st.divider()


    mae = abs(
        forecast_df["Error"]
    ).mean()


    rmse = (
        forecast_df["Error"]
        .pow(2)
        .mean()
    ) ** 0.5


    c1,c2,c3 = st.columns(3)


    with c1:

        metric_card(
            "MAE",
            f"{mae:,.0f}",
            "📉",
            "#2563EB"
        )


    with c2:

        metric_card(
            "RMSE",
            f"{rmse:,.0f}",
            "⚡",
            "#16A34A"
        )


    with c3:

        metric_card(
            "Predictions",
            len(forecast_df),
            "🤖",
            "#F59E0B"
        )


    st.divider()


    store = st.selectbox(
        "Select Store",
        ["All"] +
        sorted(
            forecast_df["Store"]
            .unique()
            .tolist()
        )
    )


    filtered = forecast_df.copy()


    if store != "All":

        filtered = filtered[
            filtered["Store"] == store
        ]


    filtered = (
        filtered
        .head(300)
        .reset_index(drop=True)
    )


    filtered["Observation"] = range(
        1,
        len(filtered)+1
    )


    fig = go.Figure()


    fig.add_trace(
        go.Scatter(
            x=filtered["Observation"],
            y=filtered["Actual_Sales"],
            name="Actual Sales"
        )
    )


    fig.add_trace(
        go.Scatter(
            x=filtered["Observation"],
            y=filtered["Predicted_Sales"],
            name="Predicted Sales"
        )
    )


    fig.update_layout(
        title="Actual vs Predicted Demand",
        template="plotly_white",
        height=550
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )


    error_fig = px.histogram(
        filtered,
        x="Error",
        title="Prediction Error Distribution"
    )


    st.plotly_chart(
        error_fig,
        use_container_width=True
    )


    st.subheader(
        "Forecast Results"
    )


    st.dataframe(
        filtered,
        use_container_width=True
    )


    st.download_button(
        "⬇ Download Forecast Results",
        filtered.to_csv(index=False),
        "forecast_results.csv",
        "text/csv"
    )
    
import joblib


from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split


def load_model():

    data = get_dashboard_data()

    df = prepare_forecasting_data(data["raw"])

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

    X_train, _, y_train, _ = train_test_split(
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

    model.fit(X_train, y_train)

    return model