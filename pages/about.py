import streamlit as st


def show():

    # ==========================================================
    # Custom Typography
    # ==========================================================

    st.markdown("""
    <style>

    /* Main Paragraphs */
    .stMarkdown p{
        font-size:20px !important;
        line-height:1.9 !important;
        color:#F1F5F9 !important;
    }

    /* Bullet Lists */
    .stMarkdown li{
        font-size:20px !important;
        line-height:1.9 !important;
        color:#F1F5F9 !important;
    }

    /* H2 */
    .stMarkdown h2{
        font-size:34px !important;
        color:#FFFFFF !important;
        font-weight:700 !important;
    }

    /* H3 */
    .stMarkdown h3{
        font-size:28px !important;
        color:#F8FAFC !important;
        font-weight:600 !important;
    }

    /* Success / Info Cards */
    [data-testid="stAlert"] p{
        font-size:19px !important;
    }

    </style>
    """, unsafe_allow_html=True)

    # ==========================================================

    st.markdown("""
    <h1 style="font-size:48px;font-weight:700;color:#F8FAFC;margin-bottom:0;">
    ℹ️ About
    </h1>

    <p style="font-size:22px;color:#CBD5E1;margin-top:-8px;">
    Project Overview & Technologies
    </p>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <h2>📈 Demand Forecasting System</h2>
    """, unsafe_allow_html=True)

    st.markdown("""
<div style="font-size:20px;line-height:1.9;color:#F1F5F9;">

The <b>Demand Forecasting System</b> is an end-to-end retail analytics application
developed to forecast weekly sales and generate business insights using Machine
Learning and Time Series Forecasting techniques.

The application combines predictive analytics with interactive dashboards to
help understand historical sales performance, evaluate forecasting models,
and support business decision-making through interactive visualizations.

</div>
""", unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
<h2>🎯 Project Objectives</h2>
""", unsafe_allow_html=True)

    st.markdown("""
- Forecast future retail demand
- Compare multiple forecasting models
- Visualize business trends
- Analyze model performance
- Support inventory and business decision-making
""")

    st.markdown("---")

    st.markdown("""
<h2>🤖 Machine Learning Models</h2>
""", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.success("""
## SARIMAX

- Time Series Forecasting

- Seasonal Pattern Detection

- Trend Modeling

- Forecast Generation
""")

    with col2:
        st.info("""
## Random Forest Regression

- Ensemble Learning

- Non-linear Pattern Detection

- Feature-based Prediction

- Robust Performance
""")

    st.markdown("---")

    st.markdown("""
<h2>🛠 Technologies Used</h2>
""", unsafe_allow_html=True)

    tech1, tech2, tech3 = st.columns(3)

    with tech1:

        st.markdown("""
### Programming

- Python

- Pandas

- NumPy
""")

    with tech2:

        st.markdown("""
### Machine Learning

- Scikit-learn

- Statsmodels
""")

    with tech3:

        st.markdown("""
### Visualization

- Streamlit

- Plotly
""")

    st.markdown("---")

    st.markdown("""
<h2>📊 Dataset</h2>
""", unsafe_allow_html=True)

    st.markdown("""
<div style="font-size:20px;line-height:1.9;color:#F1F5F9;">

The project is based on Walmart retail sales data containing:

</div>
""", unsafe_allow_html=True)

    st.markdown("""
- Weekly Sales
- Store Information
- Department Information
- Holiday Indicator
- Temperature
- Fuel Price
- CPI
- Unemployment
- Markdown Features
""")

    st.markdown("---")

    st.markdown("""
<h2>✨ Key Features</h2>
""", unsafe_allow_html=True)

    st.markdown("""
✅ Executive Dashboard

✅ Forecast Analysis

✅ Model Comparison

✅ Business Insights

✅ Interactive Visualizations

✅ Retail Analytics

✅ Machine Learning Evaluation
""")

    st.markdown("---")

    st.markdown("""
<h2>🚀 Future Enhancements</h2>
""", unsafe_allow_html=True)

    st.markdown("""
- Deep Learning Forecasting (LSTM)

- XGBoost Forecasting

- Live Data Integration

- Automated Report Generation

- Cloud Deployment

- Real-Time Predictions
""")

    st.markdown("---")

    st.success("""
**🚀 Developed as a Data Science & Business Analytics Portfolio Project**

**👩‍💻 Author:** Aastha Rana
""")