import streamlit as st
import polars as pl
import plotly.express as px

st.set_page_config(
    page_title="Digitalization in Central Asia",
    page_icon="🌐",
    layout="wide"
)

central_asia = pl.read_csv("central_asia_cleaned.csv")

st.title("Digitalization in Central Asia")

st.markdown("An analysis of internet accessibility and digital freedom in Central Asia from 2000 to 2025.")

st.header("Dataset Preview")
st.dataframe(central_asia)
