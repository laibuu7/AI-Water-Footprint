
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Water Footprint",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------
# PREMIUM CUSTOM DESIGN
# --------------------------------

st.markdown("""
<style>

.stApp {
    background: #0B1220;
    color: #E8F0F5;
}

[data-testid="stSidebar"] {
    background: #111D2D;
    border-right: 1px solid #26394B;
}

h1, h2, h3 {
    color: #E8F0F5;
}

p {
    color: #A9BBC9;
}

.metric-card {
    background: linear-gradient(135deg, #172B3B, #1D3D43);
    border: 1px solid #285B55;
    padding: 22px;
    border-radius: 15px;
    min-height: 125px;
}

.metric-label {
    color: #A9C4C4;
    font-size: 14px;
}

.metric-value {
    color: #55D6A5;
    font-size: 29px;
    font-weight: 700;
    margin-top: 10px;
}

.section-label {
    color: #55D6A5;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero {
    background: linear-gradient(110deg, #142B3A, #173C3B);
    border: 1px solid #285B55;
    border-radius: 18px;
    padding: 32px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 38px;
    color: #FFFFFF;
    margin-bottom: 8px;
}

.hero p {
    font-size: 16px;
}

div[data-testid="stMetric"] {
    background: #172B3B;
    border: 1px solid #285B55;
    padding: 18px;
    border-radius: 14px;
}

.stButton button, .stDownloadButton button {
    background: #1F8067;
    color: white;
    border-radius: 9px;
    border: none;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# LOAD DATA
# --------------------------------

@st.cache_data
def load_data():
    global_data = pd.read_csv("global_water_data.csv")
    company_data = pd.read_csv("Company_WUE_Data.csv")
    country_data = pd.read_csv("Country_Sample_Data.csv")
    return global_data, company_data, country_data

try:
    global_df, company_df, country_df = load_data()
except Exception as e:
    st.error(f"Unable to load project datasets: {e}")
    st.stop()

# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.markdown("## 💧 AQUA INSIGHT")
st.sidebar.caption("AI & Environmental Analytics")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Global Analysis",
        "Company Efficiency",
        "Data Explorer",
        "About Project"
    ]
)

st.sidebar.divider()
st.sidebar.caption("EXPLORATORY DATA ANALYSIS")
st.sidebar.caption("Built with Python & Streamlit")

# --------------------------------
# HEADER
# --------------------------------

st.markdown("""
<div class="hero">
    <div class="section-label">ENVIRONMENTAL INTELLIGENCE</div>
    <h1>AI's Water Footprint</h1>
    <p>Understanding global data centre water consumption,
    cooling requirements and sustainability.</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------
# OVERVIEW
# --------------------------------

if page == "Overview":

    st.markdown("### Research Overview")
    st.caption("A snapshot of the figures entered in the research dataset.")

    c1, c2, c3 = st.columns(3)

    c1.metric("2025 Global Estimate", "885 B L")
    c2.metric("2025 Direct Cooling", "222 B L")
    c3.metric("Global Records", len(global_df))

    st.caption(
        "These are entered research figures, not independently "
        "verified measurements. They represent different indicators."
    )

    st.divider()

    left, right = st.columns([1.5, 1])

    with left:
        st.markdown("### Global Water Consumption")

        fig = px.bar(
            global_df,
            x="Indicator",
            y="Water_Billion_Liters",
            color="Data_Type",
            hover_data=["Year", "Source"],
            template="plotly_dark",
            color_discrete_sequence=["#55D6A5", "#5278D8"]
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=430,
            xaxis_tickangle=-25
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("### Research Objectives")

        st.markdown("""
        - Explore global data centre water estimates.
        - Understand direct cooling consumption.
        - Examine company water efficiency.
        - Identify environmental challenges.
        """)

        st.markdown("### Key Consideration")

        st.info(
            "Data centre water consumption is not equivalent "
            "to AI-only water consumption."
        )

# --------------------------------
# GLOBAL ANALYSIS
# --------------------------------

elif page == "Global Analysis":

    st.markdown("### Global Water Analysis")
    st.caption("Explore estimates and future scenarios by source and year.")

    col1, col2 = st.columns(2)

    with col1:
        source_options = ["All"] + sorted(
            global_df["Source"].dropna().unique().tolist()
        )

        selected_source = st.selectbox(
            "Research Source",
            source_options
        )

    with col2:
        type_options = ["All"] + sorted(
            global_df["Data_Type"].dropna().unique().tolist()
        )

        selected_type = st.selectbox(
            "Data Classification",
            type_options
        )

    filtered = global_df.copy()

    if selected_source != "All":
        filtered = filtered[
            filtered["Source"] == selected_source
        ]

    if selected_type != "All":
        filtered = filtered[
            filtered["Data_Type"] == selected_type
        ]

    fig = px.bar(
        filtered,
        x="Indicator",
        y="Water_Billion_Liters",
        color="Data_Type",
        hover_data=["Year", "Source"],
        template="plotly_dark",
        title="Water Consumption by Indicator",
        color_discrete_sequence=["#55D6A5", "#5278D8"]
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=500,
        xaxis_tickangle=-25
    )

    st.plotly_chart(fig, use_container_width=True)
    st.markdown("### Filtered Research Records")
    st.dataframe(filtered, use_container_width=True)

# --------------------------------
# COMPANY EFFICIENCY
# --------------------------------

elif page == "Company Efficiency":

    st.markdown("### Company Water Efficiency")
    st.caption("Explore the entered Water Usage Effectiveness values.")

    fig = px.line(
        company_df,
        x="Year",
        y="WUE_L_per_kWh",
        markers=True,
        text="WUE_L_per_kWh",
        template="plotly_dark",
        title="Amazon WUE Trend",
        color_discrete_sequence=["#55D6A5"]
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=10),
        textposition="top center"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=480,
        yaxis_title="WUE (Litres per kWh)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Company Research Records")
    st.dataframe(company_df, use_container_width=True)

    st.warning(
        "Verify the entered company figures against original "
        "sustainability reports and their WUE methodology."
    )

# --------------------------------
# DATA EXPLORER
# --------------------------------

elif page == "Data Explorer":

    st.markdown("### Research Data Explorer")
    st.caption("Explore and download the available datasets.")

    dataset_name = st.selectbox(
        "Select Dataset",
        [
            "Global Water Data",
            "Company WUE Data",
            "Country Sample Data"
        ]
    )

    datasets = {
        "Global Water Data": global_df,
        "Company WUE Data": company_df,
        "Country Sample Data": country_df
    }

    selected_df = datasets[dataset_name]

    search = st.text_input("Search records")

    if search:
        mask = selected_df.astype(str).apply(
            lambda column: column.str.contains(
                search, case=False, na=False
            )
        ).any(axis=1)

        selected_df = selected_df[mask]

    st.dataframe(
        selected_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇ Download CSV",
        data=selected_df.to_csv(index=False),
        file_name="filtered_research_data.csv",
        mime="text/csv"
    )

# --------------------------------
# ABOUT PROJECT
# --------------------------------

elif page == "About Project":

    st.markdown("### About This Research")

    st.write("""
    This Exploratory Data Analysis project examines the
    relationship between expanding data centre infrastructure,
    water consumption and water efficiency.
    """)

    st.markdown("### Technologies")

    st.write(
        "Python • Pandas • NumPy • Plotly • Streamlit"
    )

    st.markdown("### Research Limitations")

    st.warning("""
    - The global dataset contains a small number of records.
    - Estimates and forecasts are not measured future outcomes.
    - The country dataset contains illustrative sample values.
    - Company WUE values require original-source verification.
    - Data centre water consumption is not AI-only consumption.
    """)

    st.markdown("### Sustainability Recommendations")

    st.markdown("""
    1. Improve cooling system efficiency.
    2. Explore water-efficient cooling technologies.
    3. Monitor water consumption regularly.
    4. Improve environmental reporting.
    5. Consider local water availability.
    """)

