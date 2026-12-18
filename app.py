
import streamlit as st
import pandas as pd
import plotly.express as px
import os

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

ARTIFACT_DIR = "GoldSense_AI_Artifacts"

# Load project reports
performance = pd.read_csv(
    f"{ARTIFACT_DIR}/final_test_performance.csv"
)

india_history = pd.read_csv(
    f"{ARTIFACT_DIR}/india_price_history.csv"
)

forecasts = pd.read_csv(
    f"{ARTIFACT_DIR}/india_forecasts.csv"
)

robustness = pd.read_csv(
    f"{ARTIFACT_DIR}/robustness_report.csv"
)

# Sidebar
st.sidebar.title("Navigation")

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

# Overview
if page == "Overview":

    st.header("Project Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Forecast Horizons", "4")
    c2.metric("Model Features", "44")
    c3.metric("Market", "Gold")
    c4.metric("Currency", "INR")

    st.markdown("### Forecasting Architecture")

    st.write(
        "Market Data → Feature Engineering → Model Training "
        "→ Forecasting → Indian Price Conversion → Analysis"
    )

    st.markdown("### Supported Forecast Horizons")
    st.write("1, 7, 30 and 90 trading sessions.")

    st.warning(
        "The stored forecasts are historical test-period outputs "
        "based on data ending 12 August 2026. They are not live forecasts."
    )

# Indian Gold Prices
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
        st.plotly_chart(fig, use_container_width=True)

# Forecast Analysis
elif page == "Forecast Analysis":

    st.header("Forecast Analysis")

    st.dataframe(
        forecasts,
        use_container_width=True
    )

    st.caption(
        "Historical forecasts generated from the 12 August 2026 "
        "test-period origin. Not current market predictions."
    )

# Model Performance
elif page == "Model Performance":

    st.header("Final Test Performance")

    st.dataframe(
        performance,
        use_container_width=True
    )

    if "Horizon" in performance.columns and "MAE_USD_oz" in performance.columns:
        fig = px.bar(
            performance,
            x="Horizon",
            y="MAE_USD_oz",
            title="Model MAE by Forecast Horizon"
        )
        st.plotly_chart(fig, use_container_width=True)

# Robustness Report
elif page == "Robustness Report":

    st.header("Model Robustness & Residual Analysis")

    st.dataframe(
        robustness,
        use_container_width=True
    )

    st.markdown(
        "Prediction intervals from the earlier calibration audit "
        "showed substantial undercoverage. They should not be treated "
        "as reliable 90% or 95% prediction intervals."
    )

st.divider()

st.caption(
    "GoldSense AI | Educational and research use | "
    "Gold futures proxy is not an official Indian retail gold quote."
)
