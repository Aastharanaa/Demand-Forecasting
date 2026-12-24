import streamlit as st
import pandas as pd

from utils.loader import load_dashboard_data
from components.metric_cards import metric_card
from components.charts import bar_chart, scatter_chart


def show():

    st.markdown(
            """
        <h1 style='font-size:48px;font-weight:700;color:white;'>
        📊 Executive Dashboard
        </h1>
        """,
            unsafe_allow_html=True
        )
    st.markdown(
            """
        <p style='font-size:20px;color:#CBD5E1;'>
        Retail Sales Performance Overview
        </p>
        """,
            unsafe_allow_html=True
        )
    st.markdown("<br>", unsafe_allow_html=True)
    df = load_dashboard_data()

    # ==============================
    # KPI SECTION
    # ==============================

    total_sales = df["Weekly_Sales"].sum()
    avg_sales = df["Weekly_Sales"].mean()
    max_sales = df["Weekly_Sales"].max()
    min_sales = df["Weekly_Sales"].min()

    c1, c2, c3, c4 = st.columns(
    [1,1,1,1],
    gap="large"
    )

    with c1:
        metric_card(
            "Total Sales",
            f"${total_sales:,.0f}",
            "💰",
            "#16A34A"
        )

    with c2:
        metric_card(
            "Average Sales",
            f"${avg_sales:,.0f}",
            "📈",
            "#2563EB"
        )

    with c3:
        metric_card(
            "Highest Sales",
            f"${max_sales:,.0f}",
            "🚀",
            "#F59E0B"
        )

    with c4:
        metric_card(
            "Lowest Sales",
            f"${min_sales:,.0f}",
            "📉",
            "#EF4444"
        )




    st.divider()

    # ======================================
    # WEEKLY SALES TREND
    # ======================================

    st.subheader("📈 Weekly Sales Trend")

    trend = (
        df.groupby("Date")["Weekly_Sales"]
        .sum()
        .reset_index()
    )

    trend["Date"] = pd.to_datetime(trend["Date"])

    import plotly.express as px

    fig = px.line(
        trend,
        x="Date",
        y="Weekly_Sales",
        markers=True,
        title="Weekly Sales Over Time"
    )

    fig.update_layout(
        title=dict(
            text="Weekly Sales Trend",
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
    
    
    st.divider()

    st.subheader("📅 Monthly Sales")

    monthly = df.copy()

    monthly["Date"] = pd.to_datetime(monthly["Date"])

    monthly["Month"] = monthly["Date"].dt.to_period("M").astype(str)

    monthly = (
        monthly.groupby("Month")["Weekly_Sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        monthly,
        x="Month",
        y="Weekly_Sales",
        color="Weekly_Sales",
        title="Monthly Sales"
    )

    fig.update_layout(
        title=dict(
            text="Monthly Sales",
            x=0.5,
            xanchor="center",
            font=dict(
                family="Poppins",
                size=28,
                color="#F8FAFC"
            )
        ),
        template="plotly_white",
        height=450,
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

    # ==============================
    # SALES BY STORE
    # ==============================

    
    st.divider()

    st.subheader("🏪 Store & Department Performance")
    
    
    col1, col2 = st.columns(2)
     
    with col1:

        store_sales = (
            df.groupby("Store")["Weekly_Sales"]
            .sum()
            .nlargest(10)
            .reset_index()
        )

        st.plotly_chart(
            bar_chart(
                store_sales,
                "Store",
                "Weekly_Sales",
                "Sales by Store"
            ),
            use_container_width=True
        )

    with col2:

        dept_sales = (
            df.groupby("Dept")["Weekly_Sales"]
            .sum()
            .reset_index()
            .sort_values("Weekly_Sales", ascending=False)
        )

        st.plotly_chart(
            bar_chart(
                dept_sales,
                "Dept",
                "Weekly_Sales",
                "Sales by Department"
            ),
            use_container_width=True
        )


    # ==============================
    # BUSINESS FACTORS
    # ==============================
   
    st.divider()

    st.subheader("🌍 External Business Factors")
    
    col3, col4 = st.columns(2)
    
    with col3:

        st.plotly_chart(
            scatter_chart(
                df,
                "Temperature",
                "Weekly_Sales",
                "Temperature vs Weekly Sales"
            ),
            use_container_width=True
        )

    with col4:

        st.plotly_chart(
            scatter_chart(
                df,
                "Fuel_Price",
                "Weekly_Sales",
                "Fuel Price vs Weekly Sales"
            ),
            use_container_width=True
        )


    # ==============================
    # HOLIDAY SALES
    # ==============================
    
    st.divider()

    st.subheader("🎉 Holiday Impact Analysis")
        
    holiday = (
        df.groupby("IsHoliday")["Weekly_Sales"]
        .mean()
        .reset_index()
    )

    holiday["IsHoliday"] = holiday["IsHoliday"].replace(
        {
            0: "Non-Holiday",
            1: "Holiday"
        }
    )

    st.plotly_chart(
        bar_chart(
            holiday,
            "IsHoliday",
            "Weekly_Sales",
            "Average Sales During Holiday vs Non-Holiday"
        ),
        use_container_width=True
    )

    st.markdown(
            """
        <h2 style='font-size:32px;color:white;'>
        Dataset Preview
        </h2>
        """,
            unsafe_allow_html=True
        )

    st.dataframe(
        df.head(20),
        use_container_width=True
    )