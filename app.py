
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="GoldSense AI",
    page_icon="🪙",
    layout="wide"
)

st.title("🪙 GoldSense AI")
st.subheader("Advanced Gold Market Intelligence & Forecasting Platform")

st.info(
    "Research dashboard | Forecasts are model estimates, "
    "not guaranteed future prices or investment advice."
)

# --------------------------------------------------
# AUTOMATIC ARTIFACT FOLDER DETECTION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

required_files = [
    "final_test_performance.csv",
    "india_price_history.csv",
    "india_forecasts.csv",
    "robustness_report.csv"
]

matches = [
    p for p in BASE_DIR.rglob("final_test_performance.csv")
    if all((p.parent / file).exists() for file in required_files)
]

if not matches:
    st.error("GoldSense AI artifact files could not be found.")

    st.write("Files detected in the repository:")

    found_files = [
        str(p.relative_to(BASE_DIR))
        for p in BASE_DIR.rglob("*")
        if p.is_file()
    ]

    st.write(found_files)
    st.stop()

ARTIFACT_DIR = matches[0].parent

# --------------------------------------------------
# LOAD PROJECT REPORTS
# --------------------------------------------------

@st.cache_data
def load_data(folder):

    performance = pd.read_csv(
        folder / "final_test_performance.csv"
    )

    india_history = pd.read_csv(
        folder / "india_price_history.csv"
    )

    forecasts = pd.read_csv(
        folder / "india_forecasts.csv"
    )

    robustness = pd.read_csv(
        folder / "robustness_report.csv"
    )

    return performance, india_history, forecasts, robustness


try:
    performance, india_history, forecasts, robustness = load_data(
        ARTIFACT_DIR
    )

except Exception as error:
    st.error(f"Error loading project data: {error}")
    st.stop()

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("GoldSense AI")
st.sidebar.caption("Market Intelligence Dashboard")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Overview",
        "Indian Gold Prices",
        "Forecast Analysis",
        "Model Performance",
        "Robustness Report"
    ]
)

# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.header("Project Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Forecast Horizons", "4")
    col2.metric("Model Features", "44")
    col3.metric("Market", "Gold")
    col4.metric("Currency", "INR")

    st.markdown("### Forecasting Architecture")

    st.write(
        "Market Data → Feature Engineering → "
        "Model Training → Forecasting → "
        "Indian Price Conversion → Analysis"
    )

    st.markdown("### Supported Forecast Horizons")

    st.write(
        "1, 7, 30 and 90 trading sessions."
    )

    st.markdown("### Technology Stack")

    st.write(
        "Python | Machine Learning | Random Forest | "
        "XGBoost | LightGBM | Scikit-learn | "
        "Pandas | Plotly | Streamlit"
    )

    st.warning(
        "The stored forecasts are historical test-period outputs "
        "based on data ending 12 August 2026. "
        "They are not live market forecasts."
    )

# --------------------------------------------------
# INDIAN GOLD PRICES
# --------------------------------------------------

elif page == "Indian Gold Prices":

    st.header("Indian Gold Price History")

    if "Date" in india_history.columns:

        india_history["Date"] = pd.to_datetime(
            india_history["Date"]
        )

        india_history = india_history.sort_values("Date")

    st.dataframe(
        india_history.tail(20),
        use_container_width=True
    )

    if "gold_24k_inr_10g" in india_history.columns:

        fig = px.line(
            india_history,
            x="Date",
            y="gold_24k_inr_10g",
            title="Theoretical 24K Gold Metal Value (INR / 10g)"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    if "gold_22k_inr_10g" in india_history.columns:

        fig = px.line(
            india_history,
            x="Date",
            y="gold_22k_inr_10g",
            title="Theoretical 22K Gold Metal Value (INR / 10g)"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# --------------------------------------------------
# FORECAST ANALYSIS
# --------------------------------------------------

elif page == "Forecast Analysis":

    st.header("Gold Price Forecast Analysis")

    st.dataframe(
        forecasts,
        use_container_width=True
    )

    st.caption(
        "Historical forecasts generated from the "
        "12 August 2026 test-period origin. "
        "These are not current market predictions."
    )

# --------------------------------------------------
# MODEL PERFORMANCE
# --------------------------------------------------

elif page == "Model Performance":

    st.header("Final Test Performance")

    st.dataframe(
        performance,
        use_container_width=True
    )

    if (
        "Horizon" in performance.columns
        and "MAE_USD_oz" in performance.columns
    ):

        fig = px.bar(
            performance,
            x="Horizon",
            y="MAE_USD_oz",
            title="Model MAE by Forecast Horizon",
            text_auto=True
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# --------------------------------------------------
# ROBUSTNESS REPORT
# --------------------------------------------------

elif page == "Robustness Report":

    st.header("Model Robustness & Residual Analysis")

    st.dataframe(
        robustness,
        use_container_width=True
    )

    st.warning(
        "Earlier calibration tests showed substantial "
        "prediction interval undercoverage. "
        "These intervals should not be treated as "
        "reliable 90% or 95% prediction intervals."
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "GoldSense AI | Educational and Research Use | "
    "Gold futures proxy is not an official Indian retail gold quote. "
    "Indian estimates exclude applicable duties, GST, "
    "local premiums and making charges."
)

