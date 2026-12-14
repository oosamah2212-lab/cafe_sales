import streamlit as st
import pandas as pd

st.title("Qahwa Corner Sales Dashboard")

df = pd.read_csv("cafe_sales.csv")

branches = ["All Branches"] + list(df["branch"].unique())
selected_branch = st.selectbox("Select a Branch", branches)

if selected_branch != "All Branches":
    filtered_df = df[df["branch"] == selected_branch]
else:
    filtered_df = df

total_rev = filtered_df["total_sar"].sum()
st.metric(label="Total Revenue (SAR)", value=f"{total_rev:,.0f} SAR")

rev_by_product = filtered_df.groupby("product")["total_sar"].sum()
st.subheader("Revenue by Product")
st.bar_chart(rev_by_product)
