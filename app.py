import streamlit as st
import pickle
import pandas as pd

# Load the model
with open("model_pickle", "rb") as f:
    model = pickle.load(f)

st.title("House Price Prediction")

area = st.number_input("Enter Area", min_value=0)

if st.button("Predict Price"):
    input_data = pd.DataFrame([[area]], columns=["area"])
    prediction = model.predict(input_data)
    st.success(f"Predicted Price: ₹{prediction[0]:,.2f}")
