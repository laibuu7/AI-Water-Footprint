
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Aqua Insight | AI Water Footprint",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. PROFESSIONAL THEME
# ==================================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #071B2C, #0B2638);
    color: #EAFBFA;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #102B3C;
    border-right: 1px solid #087E8B;
}

/* Main Content */
.block-container {
    padding-top: 2rem;
    max-width: 1500px;
}

/* Headings */
h1, h2, h3 {
    color: #38D9C0 !important;
}

/* Paragraphs */
p, label {
    color: #D5EAEF;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #12364A, #0E293A);
    border: 1px solid #087E8B;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    color: #38D9C0;
}

/* Buttons */
.stButton > button {
    background-color: #087E8B;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #38D9C0;
    color: #071B2C;
}

/* Data Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #087E8B;
    border-radius: 10px;
}

/* Input Fields */
.stSelectbox, .stMultiSelect {
    border-radius: 8px;
}

/* Dividers */
hr {
    border-color: #087E8B;
}

</style>
""", unsafe_allow_html=True)

# ======================
# 3. LOAD DATASETS
# ==================================================

def find_csv(candidates):
    for filename in candidates:
        if Path(filename).exists():
            return pd.read_csv(filename)
    raise FileNotFoundError(
        "Could not find any of these files: " + str(candidates)
    )

try:
    global_df = find_csv([
        "global_water_data.csv"
    ])

    company_df = find_csv([
        "Company_WUE_Data.csv",
        "company_water_data.csv",
        "company_wue_data.csv"
    ])

    country_df = find_csv([
        "Country_Sample_Data.csv",
        "country_sample_data.csv"
    ])

except Exception as error:
    st.error("Dataset loading problem.")
    st.exception(error)
    st.stop()

# Convert numeric columns safely

for col in ["Year", "Water_Billion_Liters"]:
    if col in global_df.columns:
        global_df[col] = pd.to_numeric(
            global_df[col], errors="coerce"
        )

for col in ["Year", "WUE_L_per_kWh"]:
    if col in company_df.columns:
        company_df[col] = pd.to_numeric(
            company_df[col], errors="coerce"
        )

# ==================================================
# 4. SIDEBAR PROFILE
# ==================================================

st.sidebar.title("💧 AQUA INSIGHT")

st.sidebar.markdown("""
<div style="
    background: linear-gradient(135deg, #12364A, #087E8B);
    padding: 14px;
    border-radius: 12px;
    margin-top: 8px;
    margin-bottom: 15px;
    border-left: 3px solid #38D9C0;
">
    <p style="
        color: #38D9C0;
        font-size: 13px;
        font-weight: 600;
        margin-bottom: 8px;
    ">WHY THIS PROJECT?</p>

    <p style="
        color: #EAFBFA;
        font-size: 13px;
        line-height: 1.6;
        margin-bottom: 0;
    ">
        💧 Behind every AI conversation is a hidden water footprint.
        Discover the water cost of our digital world — because every drop matters.
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.subheader("Project Developer")
st.sidebar.markdown("### Laiba Kamran")
st.sidebar.write("BS Robotics & Artificial Intelligence")
st.sidebar.caption("SAP ID: ******30")

st.sidebar.divider()

st.sidebar.subheader("Navigation")

page = st.sidebar.radio(
    "Select Section",
    [
        "Overview",
        "Global Analysis",
        "Company Efficiency",
        "Data Explorer",
        "Data Quality & Statistics",
        "About Project"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

# ==================================================
# 5. GLOBAL FILTERS
# ==================================================

st.sidebar.subheader("Global Data Filters")

years = sorted(
    global_df["Year"].dropna().unique().tolist()
)

sources = sorted(
    global_df["Source"].dropna().unique().tolist()
)

data_types = sorted(
    global_df["Data_Type"].dropna().unique().tolist()
)

selected_years = st.sidebar.multiselect(
    "Year",
    years,
    default=years
)

selected_sources = st.sidebar.multiselect(
    "Source",
    sources,
    default=sources
)

selected_types = st.sidebar.multiselect(
    "Data Type",
    data_types,
    default=data_types
)

filtered_global = global_df[
    global_df["Year"].isin(selected_years)
    & global_df["Source"].isin(selected_sources)
    & global_df["Data_Type"].isin(selected_types)
].copy()

# ==================================================
# 6. MAIN HEADER
# ==================================================

st.title("💧 AQUA INSIGHT")
st.subheader("AI's Water Footprint")
st.write(
    "Global Data Centre Water Consumption "
    "and Environmental Sustainability Analysis"
)

st.divider()

# ==================================================
# 7. OVERVIEW PAGE
# ==================================================

if page == "Overview":

    st.header("Research Overview")

    estimate = global_df[
        (global_df["Year"] == 2025)
        & (
            global_df["Indicator"]
            == "Total water consumption"
        )
    ]

    cooling = global_df[
        (global_df["Year"] == 2025)
        & (
            global_df["Indicator"]
            == "Direct cooling consumption"
        )
    ]

    global_value = (
        f'{estimate.iloc[0]["Water_Billion_Liters"]:,.0f} B L'
        if not estimate.empty else "N/A"
    )

    cooling_value = (
        f'{cooling.iloc[0]["Water_Billion_Liters"]:,.0f} B L'
        if not cooling.empty else "N/A"
    )

    if not company_df.empty and "WUE_L_per_kWh" in company_df.columns:
        latest = company_df.sort_values("Year").iloc[-1]
        wue_value = f'{latest["WUE_L_per_kWh"]:.2f} L/kWh'
    else:
        wue_value = "N/A"

    a, b, c, d = st.columns(4)

    a.metric("2025 Global Estimate", global_value)
    b.metric("2025 Direct Cooling", cooling_value)
    c.metric("Latest Entered WUE", wue_value)
    d.metric("Global Records", len(global_df))

    st.info(
        "These are entered research figures requiring source verification. "
        "Total data centre water use is not the same as AI-only water use."
    )

    st.divider()

    st.header("Global Water Consumption")

    if not filtered_global.empty:

        fig = px.bar(
            filtered_global,
            x="Indicator",
            y="Water_Billion_Liters",
            color="Data_Type",
            hover_data=["Year", "Source"],
            title="Global Water Consumption by Indicator",
            template="plotly_dark",
            color_discrete_sequence=["#38D9C0", "#087E8B"]
           )
        
        fig.update_layout(
           height=450,
           xaxis_tickangle=-25,
           paper_bgcolor="#071B2C",
           plot_bgcolor="#0B2638",
          font_color="#D5EAEF",
          title_font_color="#38D9C0",
          xaxis=dict(gridcolor="#245064"),
          yaxis=dict(gridcolor="#245064")
         )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Global Research Records")
        st.dataframe(
            filtered_global,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Global Data",
            filtered_global.to_csv(index=False),
            "global_water_data.csv",
            "text/csv"
        )

    else:
        st.warning("No records match the selected filters.")

    st.divider()

    st.header("Company Water Efficiency")

    if not company_df.empty:

        fig = px.line(
            company_df,
            x="Year",
            y="WUE_L_per_kWh",
            markers=True,
            title="Amazon Water Usage Effectiveness Trend",
            template="plotly_dark",
          color_discrete_sequence=["#38D9C0"]
        )

        fig.update_layout(
    height=400,
    paper_bgcolor="#071B2C",
    plot_bgcolor="#0B2638",
    font_color="#D5EAEF",
    title_font_color="#38D9C0",
    xaxis=dict(gridcolor="#245064"),
    yaxis=dict(gridcolor="#245064")
)
        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.header("Country Sample Data")

    st.warning(
        "Country records are illustrative sample values, "
        "not verified country-level measurements."
    )

    st.dataframe(
        country_df,
        use_container_width=True,
        hide_index=True
    )

# ==================================================
# 8. GLOBAL ANALYSIS PAGE
# ==================================================

elif page == "Global Analysis":

    st.header("Global Water Analysis")

    if not filtered_global.empty:

        fig = px.bar(
            filtered_global,
            x="Indicator",
            y="Water_Billion_Liters",
            color="Data_Type",
            hover_data=["Year", "Source"],
            template="plotly_dark",
            title="Filtered Water Consumption"
        )

        fig.update_layout(
            height=500,
            xaxis_tickangle=-25
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            filtered_global,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Filtered Data",
            filtered_global.to_csv(index=False),
            "filtered_global_data.csv",
            "text/csv"
        )

    else:
        st.warning("No data available for these filters.")

# ==================================================
# 9. COMPANY EFFICIENCY PAGE
# ==================================================

elif page == "Company Efficiency":

    st.header("Company Water Efficiency")

    fig = px.line(
        company_df,
        x="Year",
        y="WUE_L_per_kWh",
        markers=True,
        title="Amazon WUE Trend",
        template="plotly_dark",
        color_discrete_sequence=["#55D6A5"]
    )

    fig.update_layout(height=450)

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        company_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Verify company figures against original sustainability reports."
    )

    st.download_button(
        "Download Company Data",
        company_df.to_csv(index=False),
        "company_wue_data.csv",
        "text/csv"
    )

# ==================================================
# 10. DATA EXPLORER PAGE
# ==================================================

elif page == "Data Explorer":

    st.header("Research Data Explorer")

    choice = st.selectbox(
        "Choose Dataset",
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

    selected_df = datasets[choice]

    search = st.text_input("Search records")

    if search:
        mask = selected_df.astype(str).apply(
            lambda column: column.str.contains(
                search,
                case=False,
                na=False
            )
        ).any(axis=1)

        selected_df = selected_df[mask]

    st.dataframe(
        selected_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Selected Dataset",
        selected_df.to_csv(index=False),
        "selected_dataset.csv",
        "text/csv"
    )

# ==================================================
# 11. ABOUT PROJECT PAGE
# ==================================================    
elif page == "Data Quality & Statistics":

    st.header("Data Quality & Statistical Analysis")

    st.write("Explore the quality and structure of your datasets.")

    datasets = {
        "Global Water Data": global_df,
        "Company WUE Data": company_df,
        "Country Sample Data": country_df
    }

    choice = st.selectbox(
        "Select Dataset",
        list(datasets.keys())
    )

    analysis_df = datasets[choice]

    st.subheader("Dataset Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Records", len(analysis_df))
    c2.metric("Total Columns", len(analysis_df.columns))
    c3.metric("Missing Values", int(analysis_df.isna().sum().sum()))
    c4.metric("Duplicate Rows", int(analysis_df.duplicated().sum()))

    st.divider()

    st.subheader("Missing Value Analysis")

    missing_df = pd.DataFrame({
        "Column": analysis_df.columns,
        "Missing Values": analysis_df.isna().sum().values,
        "Missing Percentage": (
            analysis_df.isna().mean().values * 100
        ).round(2)
    })

    st.dataframe(missing_df, use_container_width=True)

    st.subheader("Data Types")

    dtype_df = pd.DataFrame({
        "Column": analysis_df.columns,
        "Data Type": analysis_df.dtypes.astype(str).values
    })

    st.dataframe(dtype_df, use_container_width=True)
    st.subheader("Advanced Statistical Analysis")

    numeric_columns = [
        col for col in analysis_df.select_dtypes(include="number").columns
        if col.lower() != "year"
    ]

    if numeric_columns:

        selected_column = st.selectbox(
            "Select Variable for Statistical Analysis",
            numeric_columns
        )

        data = analysis_df[selected_column].dropna()

        st.write(f"Statistical Summary: {selected_column}")

        c1, c2, c3 = st.columns(3)

        c1.metric("Mean", round(data.mean(), 2))
        c2.metric("Median", round(data.median(), 2))
        c3.metric("Standard Deviation", round(data.std(), 2))

        c4, c5, c6 = st.columns(3)

        c4.metric("Minimum", round(data.min(), 2))
        c5.metric("Maximum", round(data.max(), 2))
        c6.metric("Variance", round(data.var(), 2))

    else:
        st.info("No suitable numeric measurement columns available.")

        st.subheader("Statistical Distribution")

    fig = px.histogram(
        data,
        x=selected_column,
        title=f"Distribution of {selected_column}",
        nbins=5,
        template="plotly_dark"
    )

    fig.update_layout(
        xaxis_title=selected_column,
        yaxis_title="Frequency",
        title_x=0.5
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Duplicate Records")

    duplicate_rows = analysis_df.duplicated().sum()

    if duplicate_rows > 0:
        st.warning(f"{duplicate_rows} duplicate rows found.")
        st.dataframe(
            analysis_df[analysis_df.duplicated(keep=False)],
            use_container_width=True
        )
    else:
        st.success("No duplicate rows found.")
elif page == "About Project":

    st.header("About Aqua Insight")

    st.write("""
    Aqua Insight is an Exploratory Data Analysis project
    examining water consumption associated with data centres,
    cooling systems and company water efficiency.
    """)

    st.subheader("Project Objectives")

    st.markdown("""
    - Explore global data centre water estimates.
    - Examine direct cooling water consumption.
    - Study company water efficiency.
    - Understand environmental sustainability challenges.
    - Explore future water demand scenarios.
    """)

    st.subheader("Technologies Used")

    st.markdown("""
    - Python
    - Pandas
    - NumPy
    - Plotly
    - Streamlit
    """)

    st.subheader("Research Limitations")

    st.warning("""
    - The global dataset contains six records.
    - Estimates and forecasts are not actual future measurements.
    - Country records are illustrative.
    - Company WUE values require original-source verification.
    - Data centre water use must not be presented as AI-only water use.
    """)

    st.subheader("Recommendations")

    st.markdown("""
    - Improve cooling efficiency.
    - Explore water-efficient cooling technologies.
    - Monitor water consumption.
    - Improve environmental reporting.
    - Consider local water availability.
    """)

# ==================================================
# 12. FOOTER
# ==================================================

st.divider()

st.caption(
    "AQUA INSIGHT | AI WATER FOOTPRINT | "
    "Exploratory Data Analysis Project | "
    "Built with Python and Streamlit"
)
