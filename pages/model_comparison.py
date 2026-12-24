import streamlit as st
import plotly.express as px
import pandas as pd

from utils.loader import load_forecast_data
from components.metric_cards import metric_card

def show():
    df = load_forecast_data()

    st.markdown("""
        <h1 style="font-size:48px;font-weight:700;color:#F8FAFC;margin-bottom:0;">
        ⚖️ Model Comparison
        </h1>
        """, unsafe_allow_html=True)
    
    st.markdown("""
        <p style="font-size:20px;color:#CBD5E1;margin-top:-8px;">
        Performance Comparison of SARIMAX and Random Forest
        </p>
        """, unsafe_allow_html=True)
    
    st.markdown("---")

    # ======================
    # Calculate Metrics
    # ======================

    sarima_mae = df["SARIMA_Absolute_Error"].mean()
    rf_mae = df["RF_Absolute_Error"].mean()

    sarima_rmse = (df["SARIMA_Error"] ** 2).mean() ** 0.5
    rf_rmse = (df["RF_Error"] ** 2).mean() ** 0.5

    sarima_mape = df["SARIMA_Error_%"].abs().mean()
    rf_mape = df["RF_Error_%"].abs().mean()

    winner = (
        "Random Forest"
        if rf_mae < sarima_mae
        else "SARIMAX"
    )

    # ======================
    # KPI CARDS
    # ======================

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("SARIMAX MAE", f"{sarima_mae:,.2f}")

    with c2:
        metric_card("Random Forest MAE", f"{rf_mae:,.2f}")

    with c3:
        metric_card("SARIMAX RMSE", f"{sarima_rmse:,.2f}")

    with c4:
        metric_card("RF RMSE", f"{rf_rmse:,.2f}")

    st.markdown("---")

    c5, c6, c7 = st.columns(3)

    with c5:
        metric_card("SARIMAX MAPE", f"{sarima_mape:.2f}%")

    with c6:
        metric_card("RF MAPE", f"{rf_mape:.2f}%")

    with c7:
        metric_card("Best Overall Model", winner)


    # ======================
    # Comparison Chart
    # ======================
    
    
    st.divider()

    st.subheader("📊 Model Performance Evaluation")
    
    comparison = pd.DataFrame({
        "Metric": [
            "MAE",
            "RMSE",
            "MAPE"
        ],
        "SARIMAX": [
            sarima_mae,
            sarima_rmse,
            sarima_mape
        ],
        "Random Forest": [
            rf_mae,
            rf_rmse,
            rf_mape
        ]
    })

    comparison = comparison.melt(
        id_vars="Metric",
        var_name="Model",
        value_name="Value"
    )

    fig = px.bar(
        comparison,
        x="Metric",
        y="Value",
        color="Model",
        barmode="group",
        title="Model Performance Comparison"
    )

    fig.update_layout(
        title=dict(
            text="Model Performance Comparison",
            x=0.5,
            xanchor="center",
            font=dict(
                family="Poppins",
                size=28,
                color="#F8FAFC"
            )
        ),
        template="plotly_white",
        height=500,
        paper_bgcolor="#161616",
        plot_bgcolor="#161616",
        font=dict(
            family="Poppins",
            size=13,
            color="#F8FAFC"
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ======================
    # Best Model Distribution
    # ======================
    
    st.divider()

    st.subheader("🏆 Model Selection Analysis")

    model_counts = (
        df["Best_Model"]
        .value_counts()
        .reset_index()
    )

    model_counts.columns = [
        "Model",
        "Count"
    ]

    pie = px.pie(
        model_counts,
        names="Model",
        values="Count",
        hole=0.45,
        title="Best Performing Model Distribution"
    )
    
    pie.update_layout(
        title=dict(
            text="Best Performing Model Distribution",
            x=0.5,
            xanchor="center",
            font=dict(
                family="Poppins",
                size=28,
                color="#F8FAFC"
            )
        ),
        template="plotly_white",
        paper_bgcolor="#161616",
        plot_bgcolor="#161616",
        font=dict(
            family="Poppins",
            size=13,
            color="#F8FAFC"
        )
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )
    
    st.divider()

    st.subheader("📋 Model Performance Summary")
  
    st.dataframe(comparison)

    st.success(
        f"Overall Winner: **{winner}** based on the lowest Mean Absolute Error (MAE)."
    )