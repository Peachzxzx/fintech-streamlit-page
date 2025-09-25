import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Password Dashboard", layout="wide")
st.title("🔐 Password Strength Dashboard")

# โหลดข้อมูล
df = pd.read_csv("dataset.csv")


# ---- METRICS ----
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("🔢 จำนวนรหัสผ่าน", len(df))
with col2:
    st.metric("📊 ค่าเฉลี่ย Strength", f"{df['strength'].mean():.4f}")
with col3:
    st.metric("🔑 ค่าเฉลี่ย Entropy", f"{df['entropy'].mean():.2f}")

st.divider()

# ---- CHARTS ----
st.subheader("📈 Distribution of Password Strength")
fig1 = px.histogram(df, x="strength", nbins=20, title="Strength Histogram")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("📈 Distribution of Password Entropy")
fig2 = px.histogram(df, x="entropy", nbins=50, title="Entropy Histogram")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("📊 Password Class Distribution")
st.bar_chart(df["class_strength"].value_counts())
st.divider()

# ---- TABLE ----
st.subheader("📋 Raw Data Table")
st.dataframe(df)
