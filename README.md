
# GoldSense AI
### Advanced Gold Market Intelligence & Forecasting Platform

GoldSense AI is a machine-learning research platform designed to analyze gold market data, forecast future gold futures proxy prices, and estimate theoretical Indian 22K and 24K gold metal values.

## Features

- Multi-horizon forecasting: 1, 7, 30 and 90 trading sessions.
- Market indicators: Gold, USD/INR, Silver, Crude Oil and US 10-Year Yield.
- 44 engineered model features.
- Ridge Regression, Random Forest, XGBoost and LightGBM.
- Ensemble forecasting.
- SHAP-based model explainability.
- Isolation Forest anomaly detection.
- Trend classification.
- Walk-forward backtesting.
- Model performance and robustness reports.
- Indian 22K and 24K theoretical metal-value conversion.
- Interactive Streamlit dashboard.

## Technology Stack

- Python
- Pandas and NumPy
- Scikit-learn
- XGBoost
- LightGBM
- SHAP
- Plotly
- Streamlit

## Indian Gold Price Conversion

Theoretical 24K metal value:

INR per gram = Gold USD per troy ounce × USD/INR ÷ 31.1034768

Theoretical 22K value:

22K = 24K × 22/24

These calculations do not include import duties, GST, local premiums, jewellery making charges or other retail costs.

## Model Evaluation

The project uses chronological, purged train-validation-test splits and expanding-window walk-forward backtesting.

Final test metrics are available in:

- final_test_performance.csv
- robustness_report.csv

## Important Limitations

- GC=F is a gold futures proxy, not an official spot or MCX price feed.
- Stored forecasts are historical test-period outputs, not live forecasts.
- Future USD/INR movements are not forecast by the current conversion module.
- Model predictions are estimates and are not guaranteed.
- Prediction intervals from the initial calibration audit showed undercoverage and should not be treated as reliable confidence intervals.

## Run Locally

Install dependencies:

pip install -r requirements.txt

Run the dashboard:

streamlit run app.py

## Project Purpose

Educational, analytical and machine-learning research project.
