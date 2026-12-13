from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Perfume Intelligence Analytics",
    page_icon="🌸",
    layout="wide"
)

st.title("🌸 Perfume Intelligence Analytics")
st.caption(
    "Executive Dashboard - v5.0"
)

st.markdown("---")

# Overview
st.header("Project Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Perfumes",
    "42,095"
)

col2.metric(
    "Brands",
    "1,408"
)

col3.metric(
    "Rated Perfumes",
    "29,321"
)

col4.metric(
    "Period",
    "1709-2024"
)

st.markdown("---")

# Phase 1
st.header("Market Intelligence")

phase1_chart = Path(
    "outputs/charts/top_brands.png"
)

if phase1_chart.exists():
    st.image(
        str(phase1_chart),
        use_container_width=True
    )

st.markdown("---")

# Phase 2
st.header("Consumer & Perfumer Intelligence")

tabs = st.tabs(
    [
        "Brands",
        "Perfumers",
        "Weighted Ratings"
    ]
)

with tabs[0]:

    file = Path(
        "outputs/tables/brand_ratings.csv"
    )

    if file.exists():
        st.dataframe(
            pd.read_csv(file)
        )

with tabs[1]:

    file = Path(
        "outputs/tables/top_rated_perfumers.csv"
    )

    if file.exists():
        st.dataframe(
            pd.read_csv(file)
        )

with tabs[2]:

    file = Path(
        "outputs/tables/weighted_ratings.csv"
    )

    if file.exists():
        st.dataframe(
            pd.read_csv(file)
        )

st.markdown("---")

# Phase 3
st.header("Olfactory Intelligence")

tabs = st.tabs(
    [
        "Top Notes",
        "Top Accords",
        "Olfactory Signature"
    ]
)

with tabs[0]:

    file = Path(
        "outputs/tables/top_notes.csv"
    )

    if file.exists():

        st.dataframe(
            pd.read_csv(file)
        )

with tabs[1]:

    file = Path(
        "outputs/tables/top_accords.csv"
    )

    if file.exists():

        st.dataframe(
            pd.read_csv(file)
        )

with tabs[2]:

    file = Path(
        "outputs/tables/successful_olfactory_signature.csv"
    )

    if file.exists():

        st.dataframe(
            pd.read_csv(file)
        )

st.markdown("---")

# Executive Conclusions

st.header("Key Findings")

st.markdown(
"""
### Market

- Zara leads the dataset by perfume volume.
- The 2010s represent the largest release decade.

### Consumer Intelligence

- Popularity and ratings show weak correlation (0.0897).
- Jacques Guerlain leads perfumer ratings.
- Alberto Morillas leads creative output.

### Olfactory Intelligence

- Musk, Bergamot and Sandalwood dominate the market.
- Oud, White Ambergris and Grasse Jasmine emerge as indicators of excellence.
- Oriental, Resinous and Leathery profiles outperform mainstream structures.
"""
)

st.success(
    "Project Version: v5.0"
)

# python -m streamlit run src/phase_4/streamlit_dashboard.py