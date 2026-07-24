import streamlit as st
import joblib
import pandas as pd

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("models/house_price_model.pkl")
features = joblib.load("models/feature_names.pkl")

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction")
st.write("Enter the house details below to estimate the selling price.")

st.divider()

# -----------------------------
# User Inputs
# -----------------------------

overall_qual = st.slider("Overall Quality (1-10)", 1, 10, 5)

gr_liv_area = st.number_input(
    "Ground Living Area (sq ft)",
    min_value=300,
    max_value=6000,
    value=1500
)

garage_cars = st.slider(
    "Garage Capacity (Cars)",
    0,
    5,
    2
)

garage_area = st.number_input(
    "Garage Area (sq ft)",
    min_value=0,
    max_value=1500,
    value=500
)

total_bsmt_sf = st.number_input(
    "Total Basement Area (sq ft)",
    min_value=0,
    max_value=4000,
    value=800
)

first_flr_sf = st.number_input(
    "First Floor Area (sq ft)",
    min_value=300,
    max_value=4000,
    value=1000
)

full_bath = st.slider(
    "Full Bathrooms",
    0,
    5,
    2
)

tot_rooms = st.slider(
    "Total Rooms Above Ground",
    2,
    15,
    6
)

year_built = st.number_input(
    "Year Built",
    min_value=1870,
    max_value=2025,
    value=2000
)

year_remod = st.number_input(
    "Year Remodeled",
    min_value=1950,
    max_value=2025,
    value=2005
)

# -----------------------------
# Prediction
# -----------------------------

if st.button("Predict House Price"):

    input_data = pd.DataFrame([[
        overall_qual,
        gr_liv_area,
        garage_cars,
        garage_area,
        total_bsmt_sf,
        first_flr_sf,
        full_bath,
        tot_rooms,
        year_built,
        year_remod
    ]], columns=features)

    prediction = model.predict(input_data)[0]

    st.success(f"Estimated House Price: ${prediction:,.2f}")