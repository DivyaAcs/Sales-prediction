import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("📈 Sales Prediction App")

st.write("Enter marketing spend to predict sales")

# User inputs
tv = st.slider("TV Advertising Budget", 0, 300, 100)
radio = st.slider("Radio Advertising Budget", 0, 50, 25)
newspaper = st.slider("Newspaper Advertising Budget", 0, 100, 50)

# Prediction
input_data = np.array([[tv, radio, newspaper]])
prediction = model.predict(input_data)

st.subheader(f"💰 Predicted Sales: {prediction[0]:.2f}")