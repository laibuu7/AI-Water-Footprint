
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AI Water Footprint",
    page_icon="💧",
    layout="wide"
)

# Load datasets
global_df = pd.read_csv("Global_Water_Data.csv")
company_df = pd.read_csv("Company_WUE_Data.csv")
country_df = pd.read_csv("Country_Sample_Data.csv")

# Sidebar
st.sidebar.title("💧 AI Water Footprint")
page = st.sidebar.radio(
    "Navigation",
    ["Overview", "Global Analysis",
     "Company Efficiency", "Data Explorer", "About"]
)

st.title("💧 AI's Water Footprint")
st.caption("Global Data Centre Water Consumption Analysis")

# Overview
if page == "Overview":

    st.subheader("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("2025 Global Estimate", "885 B L")
    col2.metric("2025 Direct Cooling", "222 B L")
    col3.metric("Global Records", len(global_df))

    st.info(
        "This project explores data centre water consumption. "
        "Data centre water use is not identical to AI-only water use."
    )

    st.subheader("Research Objectives")

    st.markdown("""
    - Analyse global water consumption estimates.
    - Explore direct cooling water use.
    - Examine company water efficiency.
    - Understand environmental challenges.
    """)

    st.subheader("Global Water Consumption")

    fig = px.bar(
        global_df,
        x="Indicator",
        y="Water_Billion_Liters",
        color="Data_Type",
        hover_data=["Year", "Source"],
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)


# Global Analysis
elif page == "Global Analysis":

    st.subheader("Global Water Analysis")

    source = st.selectbox(
        "Select Source",
        ["All"] + sorted(global_df["Source"].unique().tolist())
    )

    filtered = global_df.copy()

    if source != "All":
        filtered = filtered[filtered["Source"] == source]

    fig = px.bar(
        filtered,
        x="Indicator",
        y="Water_Billion_Liters",
        color="Data_Type",
        hover_data=["Year", "Source"],
        template="plotly_dark",
        title="Water Consumption by Indicator"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(filtered, use_container_width=True)


# Company Efficiency
elif page == "Company Efficiency":

    st.subheader("Company Water Efficiency")

    fig = px.line(
        company_df,
        x="Year",
        y="WUE_L_per_kWh",
        markers=True,
        template="plotly_dark",
        title="Amazon WUE Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(company_df, use_container_width=True)

    st.caption(
        "Verify company figures against original reports "
        "before presenting them as official data."
    )


# Data Explorer
elif page == "Data Explorer":

    st.subheader("Explore Research Data")

    dataset = st.selectbox(
        "Choose Dataset",
        ["Global Water Data", "Company WUE Data", "Country Sample Data"]
    )

    if dataset == "Global Water Data":
        selected_df = global_df

    elif dataset == "Company WUE Data":
        selected_df = company_df

    else:
        selected_df = country_df

    st.dataframe(
        selected_df,
        use_container_width=True
    )

    st.download_button(
        "Download Selected Dataset",
        data=selected_df.to_csv(index=False),
        file_name="selected_water_data.csv",
        mime="text/csv"
    )


# About
elif page == "About":

    st.subheader("About This Project")

    st.write("""
    This project uses Exploratory Data Analysis to examine
    data centre water consumption and water efficiency.

    Technologies:
    - Python
    - Pandas
    - NumPy
    - Plotly
    - Streamlit
    """)

    st.subheader("Research Limitations")

    st.warning("""
    The dataset is small and contains estimates, forecasts,
    and illustrative sample data. Different water indicators
    must not be treated as directly equivalent.
    """)
