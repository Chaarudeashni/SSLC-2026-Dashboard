import streamlit as st

st.set_page_config(
    page_title="SSLC 2026 Dashboard",
    layout="wide"
)

st.title("SSLC 2026 Tamil Nadu Dashboard")

st.markdown("""
Welcome to the SSLC 2026 Performance Analytics Dashboard.

Use the sidebar to navigate between pages:
- Overview
- Gender Analysis
- District Insights
- Conclusions
""")

st.image(
    "assets/banner.png",
    width=1000
)