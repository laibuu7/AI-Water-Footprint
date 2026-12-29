
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Aqua Insight | AI Water Footprint",
    page_icon="💧",
    layout="wide"
)

# -----------------------------
# LOAD DATA
# -----------------------------

@st.cache_data
def load_data():
    return (
        pd.read_csv("global_water_data.csv"),
        pd.read_csv("Company_WUE_Data.csv"),
        pd.read_csv("Country_Sample_Data.csv")
    )

try:
    global_df, company_df, country_df = load_data()
except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()

# -----------------------------
# DESIGN
# -----------------------------

st.markdown("""
<style>
.stApp {
    background: #0B1220;
    color: #E8F0F5;
}
[data-testid="stSidebar"] {
    background: #111D2D;
}
.hero {
    background: linear-gradient(120deg,#142B3A,#17443E);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #285B55;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 38px;
}
.hero p {
    color: #B6CBCF;
}
.section {
    color: #55D6A5;
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
}
div[data-testid="stMetric"] {
    background: #172D3C;
    border: 1px solid #285B55;
    padding: 18px;
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------

st.sidebar.markdown("# 💧 AQUA INSIGHT")
st.sidebar.caption("Environmental Analytics Platform")

st.sidebar.markdown("""
<div style="
    background: linear-gradient(135deg,#172F40,#1C4541);
    padding:18px;
    border-radius:14px;
    border:1px solid #32675B;
    margin-top:20px;
    margin-bottom:20px;
">
    <div style="
        color:#55D6A5;
        font-size:11px;
        letter-spacing:2px;
        font-weight:bold;
    ">
        PROJECT DEVELOPER
    </div>

    <h3 style="color:white; margin-top:12px;">
        Laiba Kamran
    </h3>

    <p style="color:#B8CDD0; margin-bottom:5px;">
        BS Robotics & Artificial Intelligence
    </p>

    <p style="color:#B8CDD0; margin-bottom:0;">
        SAP ID: ******30
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()
st.sidebar.markdown("### Dashboard Filters")

years = sorted(global_df["Year"].unique().tolist())

selected_years = st.sidebar.multiselect(
    "Select Years",
    years,
    default=years
)

sources = sorted(global_df["Source"].dropna().unique().tolist())

selected_sources = st.sidebar.multiselect(
    "Select Sources",
    sources,
    default=sources
)

types = sorted(global_df["Data_Type"].dropna().unique().tolist())

selected_types = st.sidebar.multiselect(
    "Select Data Type",
    types,
    default=types
)

st.sidebar.divider()
st.sidebar.caption("AI WATER FOOTPRINT | EDA PROJECT")

# Apply filters
filtered_global = global_df[
    global_df["Year"].isin(selected_years) &
    global_df["Source"].isin(selected_sources) &
    global_df["Data_Type"].isin(selected_types)
]

# -----------------------------
# HEADER
# -----------------------------

st.markdown("""
<div class="hero">
    <p>ENVIRONMENTAL INTELLIGENCE PLATFORM</p>
    <h1>AI's Water Footprint 💧</h1>
    <p>Exploring global data centre water consumption,
    cooling systems and environmental sustainability.</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Dashboard filters apply to global water analysis. "
    "Company and country datasets are displayed separately."
)

# -----------------------------
# DYNAMIC KPI CARDS
# -----------------------------

st.markdown('<div class="section">01 | Research Overview</div>',
            unsafe_allow_html=True)

global_2025 = global_df[
    (global_df["Year"] == 2025) &
    (global_df["Indicator"] == "Total water consumption")
]

cooling_2025 = global_df[
    (global_df["Year"] == 2025) &
    (global_df["Indicator"] == "Direct cooling consumption")
]

latest_wue = company_df.sort_values("Year").iloc[-1]

k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "2025 Global Estimate",
    f'{global_2025.iloc[0]["Water_Billion_Liters"]:,.0f} B L'
    if not global_2025.empty else "N/A"
)

k2.metric(
    "2025 Direct Cooling",
    f'{cooling_2025.iloc[0]["Water_Billion_Liters"]:,.0f} B L'
    if not cooling_2025.empty else "N/A"
)

k3.metric(
    "Latest Entered WUE",
    f'{latest_wue["WUE_L_per_kWh"]:.2f} L/kWh'
)

k4.metric("Global Records", len(global_df))

st.info(
    "These are entered research figures, not independently "
    "verified measurements. Total water use and direct cooling "
    "are different indicators."
)

# -----------------------------
# GLOBAL WATER ANALYSIS
# -----------------------------

st.markdown('<div class="section">02 | Global Water Analysis</div>',
            unsafe_allow_html=True)

left, right = st.columns([1.5, 1])

with left:
    fig1 = px.bar(
        filtered_global,
        x="Indicator",
        y="Water_Billion_Liters",
        color="Data_Type",
        hover_data=["Year", "Source"],
        template="plotly_dark",
        title="Water Consumption by Indicator",
        color_discrete_sequence=["#55D6A5", "#647FEB"]
    )

    fig1.update_layout(
        height=450,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis_tickangle=-25
    )

    st.plotly_chart(fig1, use_container_width=True)

with right:
    source_summary = (
        filtered_global.groupby("Source")["Water_Billion_Liters"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        source_summary,
        names="Source",
        values="Water_Billion_Liters",
        hole=0.55,
        title="Entered Values by Source",
        template="plotly_dark"
    )

    fig2.update_layout(
        height=450,
        paper_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig2, use_container_width=True)

st.markdown("#### Global Research Records")
st.dataframe(filtered_global, use_container_width=True, hide_index=True)

st.download_button(
    "⬇ Download Global Data",
    filtered_global.to_csv(index=False),
    "global_water_data.csv",
    "text/csv"
)

# -----------------------------
# COMPANY EFFICIENCY
# -----------------------------

st.markdown('<div class="section">03 | Company Water Efficiency</div>',
            unsafe_allow_html=True)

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

fig3.update_layout(
    height=430,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    yaxis_title="WUE (Litres per kWh)"
)

st.plotly_chart(fig3, use_container_width=True)

st.markdown("#### Company Research Records")
st.dataframe(company_df, use_container_width=True, hide_index=True)

st.download_button(
    "⬇ Download Company Data",
    company_df.to_csv(index=False),
    "company_wue_data.csv",
    "text/csv"
)

st.caption(
    "Company figures must be verified against original "
    "sustainability reports and reporting methodology."
)

# -----------------------------
# COUNTRY SAMPLE DATA
# -----------------------------

st.markdown('<div class="section">04 | Country Sample Analysis</div>',
            unsafe_allow_html=True)

st.warning(
    "The country dataset is illustrative sample data, "
    "not verified country-level measurements."
)

st.dataframe(country_df, use_container_width=True, hide_index=True)

# -----------------------------
# AUTOMATED OBSERVATIONS
# -----------------------------

st.markdown('<div class="section">05 | Key Observations</div>',
            unsafe_allow_html=True)

if not filtered_global.empty:
    highest = filtered_global.loc[
        filtered_global["Water_Billion_Liters"].idxmax()
    ]

    st.write(
        f"**Highest entered figure:** "
        f"{highest['Water_Billion_Liters']} billion litres, "
        f"for {highest['Indicator']} ({highest['Year']})."
    )

    st.write(
        f"**Sources represented:** "
        f"{filtered_global['Source'].nunique()}."
    )

    st.write(
        f"**Records displayed:** {len(filtered_global)}."
    )
else:
    st.warning("No records match the selected filters.")

# -----------------------------
# PROJECT LIMITATIONS
# -----------------------------

st.markdown('<div class="section">06 | Research Limitations</div>',
            unsafe_allow_html=True)

st.warning("""
- Global research dataset contains only six records.
- Estimates and forecasts are different data types.
- Different water-use indicators are not directly interchangeable.
- Country values are illustrative sample data.
- Company WUE values require original-source verification.
- Data centre water consumption is not equivalent to AI-only consumption.
""")

st.markdown("---")
st.caption(
    "AQUA INSIGHT | Exploratory Data Analysis Project | "
    "Built with Python, Pandas, Plotly and Streamlit"
)
