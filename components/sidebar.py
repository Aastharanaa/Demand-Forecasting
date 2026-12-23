import streamlit as st


def create_sidebar():
    with st.sidebar:

        st.markdown(
            """
            <h1 style='font-size:34px;font-weight:700;margin-bottom:0;color:white;'>
            📈 Demand Forecasting
            </h1>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <p style='font-size:18px;color:#CBD5E1;margin-top:-10px;'>
            AI Powered Retail Analytics
            </p>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")

        st.markdown(
            """
            <h2 style='font-size:25px;font-weight:700;color:white;margin-bottom:8px;'>
            📂 Navigation
            </h2>
            """,
            unsafe_allow_html=True
        )

        # ---------- Bigger radio buttons + text ----------
        st.markdown(
            """
            <style>
            /* Widen sidebar so large text doesn't wrap */
            section[data-testid="stSidebar"]{
                min-width:350px !important;
                width:350px !important;
            }

            /* Space between options */
            section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"]{
                gap:1px !important;
            }

            /* Each option row */
            section[data-testid="stSidebar"] div[data-testid="stRadio"] label{
                padding:16px 18px !important;
                border-radius:14px !important;
                align-items:center !important;
            }

            section[data-testid="stSidebar"] div[data-testid="stRadio"] label:hover{
                background:rgba(255,255,255,0.12) !important;
            }

            /* Radio circle (bigger) */
            section[data-testid="stSidebar"] div[data-testid="stRadio"] label > div:first-child{
                transform:scale(1.7) !important;
                margin-right:24px !important;
                margin-left:8px !important;
            }

            /* Option text (bigger) */
            section[data-testid="stSidebar"] div[data-testid="stRadio"] label *{
                font-size:1.25rem !important;
                font-weight:600 !important;
                color:#F8FAFC !important;
                line-height:1.3 !important;
            }
            </style>
            """,
            unsafe_allow_html=True
        )

        page = st.radio(
            "Navigation",
            [
                "Executive Dashboard",
                "Forecast Analysis",
                "Model Comparison",
                "Business Insights",
                "About",
            ],
            label_visibility="collapsed"
        )

        st.markdown("---")

        st.markdown(
            """
            <h3 style='font-size:25px;font-weight:600;color:white;'>
            🤖 Models
            </h3>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div style="font-size:20px;line-height:1.9;color:#E2E8F0;">
            ✅ SARIMAX<br>
            ✅ Random Forest
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")

        st.markdown(
            """
            <h3 style='font-size:25px;font-weight:600;color:white;'>
            📁 Project
            </h3>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div style="font-size:20px;line-height:1.9;color:#E2E8F0;">
            Retail Sales Forecasting<br>
            Interactive Analytics<br>
            Business Intelligence
            </div>
            """,
            unsafe_allow_html=True
        )

    return page