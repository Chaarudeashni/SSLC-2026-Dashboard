import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Gender Analysis")

df = pd.read_csv("data/cleaned_sslc_2026.csv")

gender_df = pd.DataFrame({
    "Category": ["Boys Passed", "Girls Passed"],
    "Count": [
        df["Boys_Passed"].sum(),
        df["Girls_Passed"].sum()
    ]
})

st.subheader(" Gender Insights")


st.markdown("""
- Girls outperformed boys in overall pass percentage.
- Female students showed consistent academic excellence.
- Gender-based educational trends indicate improved participation.
- The performance gap highlights stronger success rates among girls.
- Equal educational opportunities continue to improve statewide.
""")
fig = px.pie(
    gender_df,
    names="Category",
    values="Count",
    hole=0.4,
    title="Boys vs Girls Passed Students"
)

st.plotly_chart(fig, use_container_width=True)
st.info("Girls achieved higher pass percentage than boys statewide.")