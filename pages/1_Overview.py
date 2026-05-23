import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Overview Dashboard")

df = pd.read_csv("data/cleaned_sslc_2026.csv")

# KPI

total_students = df["Total_Appeared"].sum()
total_passed = df["Total_Passed"].sum()

st.metric("Total Students", f"{total_students:,}")
st.metric("Total Passed", f"{total_passed:,}")

st.subheader("Key Analysis")

st.markdown("""
- Tamil Nadu recorded a strong overall pass percentage in SSLC 2026.
- Several districts achieved excellent academic performance.
- Student participation remained high across all districts.
- Educational performance varies slightly between regions.
- District-wise analysis helps identify top-performing areas.
""")
# Bar Chart

fig = px.bar(
    df,
    x="District",
    y="Total_Pass_%",
    color="Total_Pass_%",
    title="District-wise Pass Percentage",
)

st.plotly_chart(fig, use_container_width=True)