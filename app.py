import streamlit as st
import pandas as pd
import joblib

# Load model and scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

st.set_page_config(
    page_title="Mall Customer Segmentation",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ Mall Customer Segmentation")
st.write("Enter customer details to predict the customer segment.")

# -----------------------------
# User Inputs
# -----------------------------

gender = st.selectbox("Gender", ["Female", "Male"])
age = st.number_input(
    "Age",
    min_value=10,
    max_value=100,
    value=30
)

income = st.number_input(
    "Annual Income (k$)",
    min_value=1,
    max_value=150,
    value=50
)

score = st.slider(
    "Spending Score (1-100)",
    min_value=1,
    max_value=100,
    value=50
)

# -----------------------------
# Predict
# -----------------------------

if st.button("Predict Segment"):

    # Encode Gender
    gender = 1 if gender == "Male" else 0

    # Create DataFrame
    data = pd.DataFrame({
        "Gender": [gender],
        "Age": [age],
        "Annual Income (k$)": [income],
        "Spending Score (1-100)": [score]
    })

    # Scale input
    data_scaled = scaler.transform(data)

    # Predict cluster
    cluster = model.predict(data_scaled)[0]

    st.success(f"Customer belongs to Cluster {cluster}")

    # Description
    if cluster == 0:
        st.info("💎 High Income & High Spending Customer")

    elif cluster == 1:
        st.info("🛒 Average Income & Average Spending Customer")

    elif cluster == 2:
        st.info("💰 High Income & Low Spending Customer")

    elif cluster == 3:
        st.info("🎯 Low Income & High Spending Customer")

    else:
        st.info("📉 Low Income & Low Spending Customer")