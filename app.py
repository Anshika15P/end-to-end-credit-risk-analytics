import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load trained artifacts
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")
features = joblib.load("features.pkl")

st.title("Credit Risk Scoring Dashboard")
st.write("End-to-End Customer Behavior & Risk Analytics System")

st.sidebar.header("Customer Inputs")

limit_bal = st.sidebar.number_input("Credit Limit", 10000, 1000000, 50000)
avg_utilization = st.sidebar.slider("Average Utilization", 0.0, 2.0, 0.5)
utilization_trend = st.sidebar.slider("Utilization Trend", -1.0, 1.0, 0.0)
avg_payment_ratio = st.sidebar.slider("Average Payment Ratio", 0.0, 1.5, 1.0)
missed_payment_rate = st.sidebar.slider("Missed Payment Rate", 0.0, 1.0, 0.0)
spending_volatility = st.sidebar.slider("Spending Volatility", 0.0, 2.0, 0.2)
payment_delay_trend = st.sidebar.slider("Payment Delay Trend", -1.0, 3.0, 0.0)
max_payment_delay = st.sidebar.slider(
    "Max Payment Delay (months)",
    0, 6, 0
)
avg_payment_delay = st.sidebar.slider(
    "Average Payment Delay (months)",
    0.0, 6.0, 0.0
)
age = st.sidebar.number_input("Age", 18, 80, 30)

input_df = pd.DataFrame([[
    limit_bal,
    avg_utilization,
    utilization_trend,
    avg_payment_ratio,
    missed_payment_rate,
    spending_volatility,
    payment_delay_trend,
    age,
    max_payment_delay,
    avg_payment_delay
]], columns=features)


input_scaled = scaler.transform(input_df)

pd_value = model.predict_proba(input_scaled)[0, 1]
risk_score = (1 - pd_value) * 100

if risk_score >= 70:
    risk_segment = "Low Risk"
elif risk_score >= 40:
    risk_segment = "Medium Risk"
else:
    risk_segment = "High Risk"

st.subheader("Risk Assessment")

st.metric("Probability of Default", f"{pd_value:.2%}")
st.metric("Risk Score", f"{risk_score:.1f}")
st.metric("Risk Segment", risk_segment)