import streamlit as st
import joblib
import pandas as pd

# Page config
st.set_page_config(page_title="Flight Price AI", layout="centered")

# Load model
model = joblib.load("flight_price_model.pkl")
model_columns = joblib.load("model_columns.pkl")

# Custom CSS (modern card look)
st.markdown("""
    <style>
    .main {
        background-color: #0f172a;
    }
    .block-container {
        padding-top: 2rem;
    }
    .card {
        background-color: #1e293b;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0px 0px 20px rgba(0,0,0,0.3);
    }
    h1 {
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1>✈ Smart Flight Price Predictor</h1>", unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)

# Input fields
col1, col2 = st.columns(2)

with col1:
    Day = st.number_input("Journey Day", 1, 31, 15)
    Month = st.number_input("Journey Month", 1, 12, 6)
    Dep_hour = st.slider("Departure Hour", 0, 23, 10)

with col2:
    Dep_min = st.slider("Departure Minute", 0, 59, 30)
    Total_Stops = st.selectbox("Total Stops", [0,1,2,3])

st.markdown("<br>", unsafe_allow_html=True)

if st.button("🚀 Predict Now", use_container_width=True):

    input_data = pd.DataFrame([[Dep_hour, Dep_min, Day, Month, Total_Stops]],
                              columns=["Dep_hour","Dep_min","Day","Month","Total_Stops"])

    for col in model_columns:
        if col not in input_data.columns:
            input_data[col] = 0

    input_data = input_data[model_columns]

    prediction = model.predict(input_data)

    st.success(f"💰 Estimated Ticket Price: ₹ {int(prediction[0])}")

st.markdown('</div>', unsafe_allow_html=True)