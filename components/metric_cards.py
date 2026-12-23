import streamlit as st


def metric_card(
    title,
    value,
    icon="📊",
    color="#2563EB",
):

    html = f"""
<div style="
background:#FFFFFF;
border-radius:18px;
padding:22px;
border-top:6px solid {color};
box-shadow:0 8px 22px rgba(15,23,42,0.08);
height:160px;
overflow:hidden;
">

<div style="
display:flex;
justify-content:space-between;
align-items:center;
">

<div style="
font-size:17px;
font-weight:600;
color:#64748B;
">
{title}
</div>

<div style="
font-size:32px;
">
{icon}
</div>

</div>


<div style="
margin-top:22px;
font-size:28px;
font-weight:700;
color:{color};
word-wrap:break-word;
">
{value}
</div>

</div>
"""

    st.markdown(
        html,
        unsafe_allow_html=True
    )