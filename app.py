import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Aqua Insight",
    page_icon="💧",
    layout="wide"
)

@st.cache_data
def load_data():
    global_data = pd.read_csv("global_water_data.csv")
    company_data = pd.read_csv("Company_WUE_Data.csv")
    country_data = pd.read_csv("Country_Sample_Data.csv")

    return global_data, company_data, country_data

global_df, company_df, country_df = load_data()
