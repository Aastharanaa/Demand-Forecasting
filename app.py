import streamlit as st

from components.sidebar import create_sidebar

from pages import (
    executive,
    forecasting,
    model_comparison,
    business_insights,
    about
 )

# -------------------------------------------------

st.set_page_config(
    page_title="Demand Forecasting System",
    page_icon="📈",
    layout="wide"
)

st.markdown("""
<style>
[data-testid="stSidebar"]{
    background: rgba(15,23,42,0.55) !important;
    backdrop-filter: blur(10px) !important;
    -webkit-backdrop-filter: blur(10px) !important;
}

[data-testid="stSidebar"] > div{
    background: rgba(15,23,42,0.55) !important;
}
</style>
""", unsafe_allow_html=True)

from pathlib import Path
import base64
import streamlit as st


def set_background():

    with open("assets/background.webp", "rb") as f:
        data = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>

        /* Entire app background */
        .stApp {{
            background: url("data:image/webp;base64,{data}") center center fixed;
            background-size: cover;
        }}

        /* Make all main containers transparent */
        [data-testid="stAppViewContainer"] {{
            background: transparent !important;
        }}

        [data-testid="stMain"] {{
            background: transparent !important;
        }}

        [data-testid="stMainBlockContainer"] {{
            background: transparent !important;
        }}

        .main {{
            background: transparent !important;
        }}

        .block-container {{
            background: rgba(255,255,255,0.55);
            border-radius: 20px;
            backdrop-filter: blur(8px);
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


set_background()

# -------------------------------------------------

page = create_sidebar()

# -------------------------------------------------

if page == "Executive Dashboard":
    executive.show()

elif page == "Forecast Analysis":
    forecasting.show()

elif page == "Model Comparison":
    model_comparison.show()

elif page == "Business Insights":
    business_insights.show()

elif page == "About":
    about.show()
    

st.markdown("""
<style>

.kpi-card{
    background: linear-gradient(145deg,#0f172a,#1e293b);
    border:1px solid rgba(255,255,255,.08);
    border-radius:20px;
    padding:22px;
    transition:0.3s;
    box-shadow:0 8px 30px rgba(0,0,0,.35);
}

.kpi-card:hover{
    transform:translateY(-4px);
    box-shadow:0 15px 35px rgba(0,0,0,.45);
}

.kpi-title{
    color:#94a3b8;
    font-size:15px;
    font-weight:500;
}

.kpi-value{
    color:white;
    font-size:42px;
    font-weight:700;
    margin-top:8px;
}

.kpi-change{
    color:#22c55e;
    font-size:17px;
    font-weight:600;
}

.kpi-sub{
    color:#94a3b8;
    font-size:13px;
}

</style>
""",unsafe_allow_html=True)