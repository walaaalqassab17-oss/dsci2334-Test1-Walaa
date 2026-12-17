import pandas as pd
import streamlit as st
import matplotlip.express as px
import seaborn as sns

st.title("TechMart Sales Dashboard Walaa Alqassab")          # add your name here

df = pd.read_csv("orders.csv")
df["revenue"] = df["quantity"] * df["unit_price"]

city = st.sidebar.selectbox("City", ["All", "Riyadh", "Jeddah", "Dammam"], index=0)
view = df if city == "All" else df[df["city"] == city]

c1, c2 = st.columns(2)
c1.metric("Orders", len(view))
c2.metric("Revenue (SAR)", f"{view['revenue'].sum():,.0f}")

st.subheader("Revenue by product")
top = view.groupby("product", as_index=False)["revenue"].sum().sort_values("revenue")
fig = px.bar(top, x="revenue", y="product", orientation="h", labels={"revenue": "Revenue (SAR)", "product": ""})
st.plotly_chart(fig)
