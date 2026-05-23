import streamlit as st
import pandas as pd
import plotly.express as px

st.title("District Insights")

df = pd.read_csv("data/cleaned_sslc_2026.csv")

top10 = df.sort_values(
    by="Total_Pass_%",
    ascending=False
).head(10)
st.subheader("District Insights")

st.markdown("""
- Chennai recorded one of the highest student appearances.
- Top districts maintained excellent pass percentages.
- Some districts require focused academic improvement.
- District-wise analytics helps identify educational strengths.
- Regional comparison supports better educational planning.
""")
fig = px.histogram(
    top10,
    x="District",
    y="Total_Passed",
    text_auto=True,
    title="Top 10 Districts"
)

st.plotly_chart(fig, use_container_width=True)
st.success("Top districts crossed 97% pass percentage.")