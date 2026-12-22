import streamlit as st
import pandas as pd
import joblib

@st.cache_resource
def load_model():
    return joblib.load("flight_model.pkl")

model = load_model()

st.title("✈️ Flight Price Predictor")

cities = ["Delhi", "Mumbai", "Bangalore", "Kolkata", "Hyderabad", "Chennai"]
times = ["Early_Morning", "Morning", "Afternoon", "Evening", "Night", "Late_Night"]

travel_class = st.selectbox("Class", ["Economy", "Business"])
airlines = (["Air_India", "Vistara"] if travel_class == "Business"
            else ["AirAsia", "Air_India", "GO_FIRST", "Indigo", "SpiceJet", "Vistara"])
airline = st.selectbox("Airline", airlines)
source = st.selectbox("From", cities)
destination = st.selectbox("To", [c for c in cities if c != source])
departure = st.selectbox("Departure time", times)
arrival = st.selectbox("Arrival time", times)
stops = st.selectbox("Stops", ["zero", "one", "two_or_more"])
duration = st.number_input("Duration (hours)", 0.8, 50.0, 2.5)
days_left = st.slider("Days left before flight", 1, 49, 15)

if st.button("Predict price"):
    row = pd.DataFrame(0, index=[0], columns=model.feature_names_in_)
    row["duration"] = duration
    row["days_left"] = days_left
    for col, value in [("airline", airline), ("source_city", source),
                       ("departure_time", departure), ("stops", stops),
                       ("arrival_time", arrival), ("destination_city", destination),
                       ("class", travel_class)]:
        row[f"{col}_{value}"] = 1
    price = model.predict(row)[0]
    st.success(f"Estimated price: ₹{price:,.0f}")
