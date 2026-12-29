
import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Aqua Insight | AI Water Footprint",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. LOAD DATASETS
# =====================================================

@st.cache_data
def load_data():

    global_data = pd.read_csv("global_water_data.csv")
    company_data = pd.read_csv("Company_WUE_Data.csv")
    country_data = pd.read_csv("Country_Sample_Data.csv")

    return global_data, company_data, country_data


try:
    global_df, company_df, country_df = load_data()

except Exception as error:
    st.error("Unable to load project datasets.")
    st.exception(error)
    st.stop()


# =====================================================
# 3. CUSTOM CSS DESIGN
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1220;
    color: #E8F0F5;
}

[data-testid="stSidebar"] {
    background-color: #111D2D;
    border-right: 1px solid #26394B;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #F0F5F8;
}

p {
    color: #B6C5D0;
}

.hero {
    background: linear-gradient(120deg, #142B3A, #17443E);
    padding: 32px;
    border-radius: 18px;
    border: 1px solid #32675B;
    margin-bottom: 28px;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 38px;
    margin-bottom: 10px;
}

.hero p {
    color: #C0D4D6;
    font-size: 15px;
}

.section-title {
    color: #55D6A5;
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

.profile-card {
    background: linear-gradient(135deg, #172F40, #1C4541);
    border: 1px solid #32675B;
    border-radius: 14px;
    padding: 18px;
    margin-top: 15px;
    margin-bottom: 20px;
}

.profile-label {
    color: #55D6A5;
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 2px;
}

.profile-name {
    color: #FFFFFF;
    font-size: 21px;
    font-weight: bold;
    margin-top: 10px;
}

.profile-detail {
    color: #C2D5D9;
    font-size: 12px;
    margin-top: 8px;
}

div[data-testid="stMetric"] {
    background: #172D3C;
    border: 1px solid #285B55;
    padding: 18px;
    border-radius: 14px;
}

div[data-testid="stMetricValue"] {
    color: #55D6A5;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #285B55;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 4. SIDEBAR - BRANDING AND STUDENT PROFILE
# =====================================================

st.sidebar.markdown("""
<h2 style="color:#55D6A5;">
    💧 AQUA INSIGHT
</h2>
<p style="color:#A9BBC9; font-size:13px;">
    Environmental Analytics Platform
</p>
""", unsafe_allow_html=True)


# Student information card
# Note: This information is visible on your public website.

st.sidebar.markdown("""
<div class="profile-card">

    <div class="profile-label">
        PROJECT DEVELOPER
    </div>

    <div class="profile-name">
        Laiba Kamran
    </div>

    <div class="profile-detail">
        BS Robotics & Artificial Intelligence (BS RAI)
    </div>

    <div class="profile-detail">
        SAP ID: 70181030
    </div>

</div>
""", unsafe_allow_html=True)


st.sidebar.divider()


# =====================================================
# 5. SIDEBAR FILTERS
# =====================================================

st.sidebar.markdown("### DASHBOARD FILTERS")

years = sorted(global_df["Year"].dropna().unique().tolist())

selected_years = st.sidebar.multiselect(
    "Select Years",
    options=years,
    default=years
)

sources = sorted(
    global_df["Source"].dropna().unique().tolist()
)

selected_sources = st.sidebar.multiselect(
    "Select Sources",
    options=sources,
    default=sources
)

data_types = sorted(
    global_df["Data_Type"].dropna().unique().tolist()
)

selected_types = st.sidebar.multiselect(
    "Select Data Type",
    options=data_types,
    default=data_types
)


# Apply filters to global dataset
filtered_global = global_df[
    global_df["Year"].isin(selected_years)
    & global_df["Source"].isin(selected_sources)
    & global_df["Data_Type"].isin(selected_types)
].copy()


st.sidebar.divider()

st.sidebar.caption(
    "AI WATER FOOTPRINT | EDA PROJECT"
)

st.sidebar.caption(
    "Developed using Python and Streamlit"
)


# =====================================================
# 6. MAIN DASHBOARD HEADER
# =====================================================

st.markdown("""
<div class="hero">

    <p style="color:#55D6A5; font-weight:bold;
    letter-spacing:2px;">
        ENVIRONMENTAL INTELLIGENCE PLATFORM
    </p>

    <h1>AI's Water Footprint 💧</h1>

    <p>
        Exploring global data centre water consumption,
        cooling requirements and environmental sustainability.
    </p>

</div>
""", unsafe_allow_html=True)


st.caption(
    "The sidebar filters apply to the global water analysis. "
    "Company and country datasets are displayed separately."
)


# =====================================================
# 7. RESEARCH OVERVIEW - KPI CARDS
# =====================================================

st.markdown(
    '<div class="section-title">01 | RESEARCH OVERVIEW</div>',
    unsafe_allow_html=True
)


# Find 2025 global estimate
global_2025 = global_df[
    (global_df["Year"] == 2025)
    & (global_df["Indicator"] == "Total water consumption")
]


# Find 2025 direct cooling
cooling_2025 = global_df[
    (global_df["Year"] == 2025)
    & (global_df["Indicator"] == "Direct cooling consumption")
]


# Find latest company WUE record
latest_company = company_df.sort_values("Year").iloc[-1]


global_value = (
    f'{global_2025.iloc[0]["Water_Billion_Liters"]:,.0f} B L'
    if not global_2025.empty else "N/A"
)

cooling_value = (
    f'{cooling_2025.iloc[0]["Water_Billion_Liters"]:,.0f} B L'
    if not cooling_2025.empty else "N/A"
)

wue_value = f'{latest_company["WUE_L_per_kWh"]:.2f} L/kWh'


k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "2025 Global Estimate",
    global_value
)

k2.metric(
    "2025 Direct Cooling",
    cooling_value
)

k3.metric(
    "Latest Entered WUE",
    wue_value
)

k4.metric(
    "Global Records",
    len(global_df)
)


st.info(
    "The figures shown are entered research values, not "
    "independently verified measurements. Total water use "
    "and direct cooling are different indicators."
)


# =====================================================
# 8. GLOBAL WATER ANALYSIS
# =====================================================

st.markdown(
    '<div class="section-title">02 | GLOBAL WATER ANALYSIS</div>',
    unsafe_allow_html=True
)


if not filtered_global.empty:

    col1, col2 = st.columns([1.5, 1])

    with col1:

        fig1 = px.bar(
            filtered_global,
            x="Indicator",
            y="Water_Billion_Liters",
            color="Data_Type",
            hover_data=["Year", "Source"],
            title="Global Water Consumption by Indicator",
            template="plotly_dark",
            color_discrete_sequence=["#55D6A5", "#647FEB"]
        )

        fig1.update_layout(
            height=430,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_tickangle=-25
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with col2:

        fig2 = px.bar(
            filtered_global,
            x="Source",
            y="Water_Billion_Liters",
            color="Data_Type",
            title="Research Values by Source",
            hover_data=["Year", "Indicator"],
            template="plotly_dark",
            barmode="group",
            color_discrete_sequence=["#55D6A5", "#647FEB"]
        )

        fig2.update_layout(
            height=430,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

else:

    st.warning(
        "No global records match your selected filters. "
        "Change the sidebar filters to display the charts."
    )


st.markdown("#### Global Research Data")

st.dataframe(
    filtered_global,
    use_container_width=True,
    hide_index=True
)


st.download_button(
    label="⬇ Download Global Water Data",
    data=filtered_global.to_csv(index=False),
    file_name="global_water_data.csv",
    mime="text/csv"
)


# =====================================================
# 9. COMPANY WATER EFFICIENCY
# =====================================================

st.markdown(
    '<div class="section-title">03 | COMPANY WATER EFFICIENCY</div>',
    unsafe_allow_html=True
)


fig3 = px.line(
    company_df,
    x="Year",
    y="WUE_L_per_kWh",
    markers=True,
    text="WUE_L_per_kWh",
    title="Amazon Water Usage Effectiveness Trend",
    template="plotly_dark",
    color_discrete_sequence=["#55D6A5"]
)

fig3.update_traces(
    line=dict(width=3),
    marker=dict(size=10),
    textposition="top center"
)

fig3.update_layout(
    height=430,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    yaxis_title="WUE (Litres per kWh)",
    xaxis_title="Year"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)


st.markdown("#### Company Research Data")

st.dataframe(
    company_df,
    use_container_width=True,
    hide_index=True
)


st.download_button(
    label="⬇ Download Company WUE Data",
    data=company_df.to_csv(index=False),
    file_name="company_wue_data.csv",
    mime="text/csv"
)


st.caption(
    "Company WUE values should be checked against original "
    "sustainability reports and their measurement methodology."
)


# =====================================================
# 10. COUNTRY SAMPLE ANALYSIS
# =====================================================

st.markdown(
    '<div class="section-title">04 | COUNTRY SAMPLE ANALYSIS</div>',
    unsafe_allow_html=True
)


st.warning(
    "The country dataset contains illustrative sample values. "
    "It must not be presented as verified country-level research."
)


st.dataframe(
    country_df,
    use_container_width=True,
    hide_index=True
)


st.download_button(
    label="⬇ Download Country Sample Data",
    data=country_df.to_csv(index=False),
    file_name="country_sample_data.csv",
    mime="text/csv"
)


# =====================================================
# 11. AUTOMATED OBSERVATIONS
# =====================================================

st.markdown(
    '<div class="section-title">05 | AUTOMATED OBSERVATIONS</div>',
    unsafe_allow_html=True
)


if not filtered_global.empty:

    highest_record = filtered_global.loc[
        filtered_global["Water_Billion_Liters"].idxmax()
    ]

    st.markdown(
        f"""
        **Highest entered value:** 
        {highest_record["Water_Billion_Liters"]} billion litres.

        **Indicator:** {highest_record["Indicator"]}

        **Year:** {highest_record["Year"]}

        **Source:** {highest_record["Source"]}

        **Records after filtering:** {len(filtered_global)}

        **Sources represented:** 
        {filtered_global["Source"].nunique()}
        """
    )

else:

    st.warning(
        "No observations can be generated because "
        "no records match the selected filters."
    )


# =====================================================
# 12. RESEARCH LIMITATIONS
# =====================================================

st.markdown(
    '<div class="section-title">06 | RESEARCH LIMITATIONS</div>',
    unsafe_allow_html=True
)


st.warning("""
1. The global dataset contains only six records.
2. Estimates and forecasts are not measured future outcomes.
3. Different water-use indicators cannot be treated as equivalent.
4. The country dataset contains illustrative sample values.
5. Company WUE values require original-source verification.
6. Data centre water consumption is not equivalent to AI-only consumption.
""")


# =====================================================
# 13. PROJECT RECOMMENDATIONS
# =====================================================

st.markdown(
    '<div class="section-title">07 | RECOMMENDATIONS</div>',
    unsafe_allow_html=True
)


r1, r2 = st.columns(2)

with r1:

    st.markdown("""
    **Water Efficiency**

    - Improve cooling-system efficiency.
    - Monitor water usage regularly.
    - Explore water-efficient cooling technologies.
    """)

with r2:

    st.markdown("""
    **Environmental Sustainability**

    - Improve environmental reporting.
    - Consider local water availability.
    - Support responsible data centre planning.
    """)


# =====================================================
# 14. FOOTER
# =====================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center; padding:15px;">

    <p style="color:#55D6A5; font-weight:bold;">
        AQUA INSIGHT | AI WATER FOOTPRINT
    </p>

    <p style="font-size:12px; color:#A9BBC9;">
        Exploratory Data Analysis Project
        <br>
        Developed using Python, Pandas, Plotly and Streamlit
        <br>
        BS Robotics & Artificial Intelligence
    </p>

</div>
""", unsafe_allow_html=True)
