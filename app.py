import streamlit as st
import pandas as pd
import joblib
import numpy as np

clf_model = joblib.load("classification_model.pkl")
reg_model = joblib.load("regression_model.pkl")

st.set_page_config(page_title="Real Estate Investment Advisor", layout="wide")

st.title("Real Estate Investment Advisor")
st.markdown("Predict **investment potential** and **future property value** using ML")

st.sidebar.header("Enter Property Details")

city = st.sidebar.selectbox("City", ["Mumbai", "Bangalore", "Delhi", "Pune", "Hyderabad"])
property_type = st.sidebar.selectbox("Property Type", ["Apartment", "Villa", "House"])
furnished = st.sidebar.selectbox("Furnished Status", ["Unfurnished", "Semi-Furnished", "Fully Furnished"])

bhk = st.sidebar.slider("BHK", 1, 6, 2)
size = st.sidebar.number_input("Size (Sq Ft)", min_value=300, max_value=5000, value=1000)
price = st.sidebar.number_input("Current Price (Lakhs)", min_value=10.0, max_value=500.0, value=50.0)
year_built = st.sidebar.number_input("Year Built", min_value=1980, max_value=2025, value=2015)

CURRENT_YEAR = 2025

input_df = pd.DataFrame([{
    "City": city,
    "Property_Type": property_type,
    "Furnished_Status": furnished,
    "BHK": bhk,
    "Size_in_SqFt": size,
    "Price_in_Lakhs": price,
    "Year_Built": year_built
}])

input_df["Age_of_Property"] = CURRENT_YEAR - input_df["Year_Built"]
input_df["Price_per_SqFt"] = (price * 100000) / size

if st.button("Analyze Investment"):

    invest_pred = clf_model.predict(input_df)[0]
    invest_prob = clf_model.predict_proba(input_df)[0][1]

    future_price = reg_model.predict(input_df)[0]

    st.subheader("📊 Investment Analysis Result")

    col1, col2 = st.columns(2)

    with col1:
        if invest_pred == 1:
            st.success("✅ GOOD Investment Opportunity")
        else:
            st.error("❌ NOT a Good Investment")

        st.metric("Confidence Score", f"{invest_prob:.2%}")

    with col2:
        st.metric("Estimated Price After 5 Years (Lakhs)", round(future_price, 2))