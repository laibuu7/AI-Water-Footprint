
# --------------------------------
# SIDEBAR - STUDENT PROFILE & FILTERS
# --------------------------------

st.sidebar.markdown("""
<div style="padding: 10px 0 15px 0;">
    <h2 style="color:#55D6A5; margin-bottom:5px;">
        💧 AQUA INSIGHT
    </h2>
    <p style="color:#A9BBC9; font-size:13px;">
        Environmental Analytics Platform
    </p>
</div>
""", unsafe_allow_html=True)

# Student Profile Card
st.sidebar.markdown("""
<div style="
    background:linear-gradient(135deg,#172F40,#1C4541);
    padding:20px;
    border-radius:14px;
    border:1px solid #32675B;
    margin:10px 0 20px 0;
">

    <p style="
        color:#55D6A5;
        font-size:11px;
        font-weight:bold;
        letter-spacing:2px;
        margin-bottom:12px;
    ">
        PROJECT DEVELOPER
    </p>

    <h3 style="
        color:#FFFFFF;
        margin:0 0 10px 0;
        font-size:21px;
    ">
        Laiba Kamran
    </h3>

    <p style="
        color:#C2D5D9;
        font-size:13px;
        margin-bottom:8px;
    ">
        BS Robotics & Artificial Intelligence (BS RAI)
    </p>

    <p style="
        color:#C2D5D9;
        font-size:13px;
        margin-bottom:0;
    ">
        SAP ID: 70181030
    </p>

</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

# Navigation
st.sidebar.markdown("### NAVIGATION")

page = st.sidebar.radio(
    "Select Dashboard Section",
    [
        "Overview",
        "Global Analysis",
        "Company Efficiency",
        "Data Explorer",
        "About Project"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

# Dashboard Filters
st.sidebar.markdown("### DASHBOARD FILTERS")

years = sorted(global_df["Year"].unique().tolist())

selected_years = st.sidebar.multiselect(
    "Select Years",
    years,
    default=years
)

sources = sorted(
    global_df["Source"].dropna().unique().tolist()
)

selected_sources = st.sidebar.multiselect(
    "Select Sources",
    sources,
    default=sources
)

types = sorted(
    global_df["Data_Type"].dropna().unique().tolist()
)

selected_types = st.sidebar.multiselect(
    "Select Data Type",
    types,
    default=types
)

st.sidebar.divider()

st.sidebar.caption(
    "AI WATER FOOTPRINT | EDA PROJECT"
)
st.sidebar.caption(
    "Developed using Python & Streamlit"
)

# Apply global filters
filtered_global = global_df[
    global_df["Year"].isin(selected_years) &
    global_df["Source"].isin(selected_sources) &
    global_df["Data_Type"].isin(selected_types)
]
