import streamlit as st
import plotly.express as px

from utils.loader import load_dashboard_data

def show():

    df = load_dashboard_data()

    st.markdown("""
        <h1 style="font-size:48px;font-weight:700;color:#F8FAFC;margin-bottom:0;">
        💡 Business Insights
        </h1>
        """, unsafe_allow_html=True)
    
    st.markdown("""
        <p style="font-size:20px;color:#CBD5E1;margin-top:-8px;">
        Retail Sales Performance & Business Intelligence
        </p>
        """, unsafe_allow_html=True)
    
    st.markdown("---")

    # ====================================
    # KPI SECTION
    # ====================================

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Stores", df["Store"].nunique())
    col2.metric("Departments", df["Dept"].nunique())
    col3.metric("Holiday Weeks", int(df["IsHoliday"].sum()))
    col4.metric("Records", len(df))

    # ====================================
    # STORE PERFORMANCE
    # ====================================
    st.divider()

    st.subheader("🏪 Store & Department Performance")
    
    store_sales = (
        df.groupby("Store")["Weekly_Sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        store_sales,
        x="Store",
        y="Weekly_Sales",
        color="Weekly_Sales",
        title="Total Sales by Store"
    )

    fig.update_layout(
        title=dict(
            text=fig.layout.title.text,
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

    st.plotly_chart(fig, use_container_width=True)

    # ====================================
    # DEPARTMENT PERFORMANCE
    # ====================================

    dept_sales = (
        df.groupby("Dept")["Weekly_Sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        dept_sales,
        x="Dept",
        y="Weekly_Sales",
        color="Weekly_Sales",
        title="Total Sales by Department"
    )

    fig.update_layout(
            title=dict(
                text=fig.layout.title.text,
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

    st.plotly_chart(fig, use_container_width=True)
    
    # ====================================
    # TEMPERATURE
    # ====================================
    
    st.divider()

    st.subheader("🌍 External Business Factors")

    left, right = st.columns(2)

    with left:

        fig = px.scatter(
            df,
            x="Temperature",
            y="Weekly_Sales",
            trendline="ols",
            title="Temperature vs Weekly Sales"
        )

        fig.update_layout(
            title=dict(
                text=fig.layout.title.text,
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

        st.plotly_chart(fig, use_container_width=True)

    # ====================================
    # FUEL PRICE
    # ====================================

    with right:

        fig = px.scatter(
            df,
            x="Fuel_Price",
            y="Weekly_Sales",
            trendline="ols",
            title="Fuel Price vs Weekly Sales"
        )

        fig.update_layout(
        title=dict(
            text=fig.layout.title.text,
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

        st.plotly_chart(fig, use_container_width=True)

    # ====================================
    # HOLIDAY IMPACT
    # ====================================
    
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
            1: "Holiday",
            False: "Non-Holiday",
            True: "Holiday"
        }
    )

    fig = px.bar(
        holiday,
        x="IsHoliday",
        y="Weekly_Sales",
        color="IsHoliday",
        title="Average Weekly Sales During Holiday & Non-Holiday Weeks"
    )

    fig.update_layout(
            title=dict(
                text=fig.layout.title.text,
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

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ====================================
    # BUSINESS SUMMARY
    # ====================================

    top_store = (
        store_sales.sort_values(
            "Weekly_Sales",
            ascending=False
        )
        .iloc[0]
    )

    top_department = (
        dept_sales.sort_values(
            "Weekly_Sales",
            ascending=False
        )
        .iloc[0]
    )

    st.subheader("📌 Key Business Insights")

    st.info(f"""
    ### Executive Summary

    • 🏪 Highest Revenue Store: **Store {int(top_store['Store'])}**

    • 📦 Highest Revenue Department: **Department {int(top_department['Dept'])}**

    • 📈 Total Sales: **${df['Weekly_Sales'].sum():,.0f}**

    • 💰 Average Weekly Sales: **${df['Weekly_Sales'].mean():,.0f}**

    • 🎯 This dashboard summarizes historical retail performance and highlights important business trends that can support inventory planning and demand forecasting.
    """)

    st.markdown("---")

    st.subheader("Dataset Preview")

    st.dataframe(df)