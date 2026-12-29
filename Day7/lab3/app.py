
import streamlit as st

import pickle

import numpy as np


# Load model
with open("model.pkl", "rb") as file:

    model = pickle.load(file)


# Page title
st.title("Breast Cancer Prediction")

st.write("Enter the following details to predict the result")


# Take user input
radius = st.number_input(
    "Enter Mean Radius",
    min_value=0.0,
    value=15.0
)

texture = st.number_input(
    "Enter Mean Texture",
    min_value=0.0,
    value=20.0
)


# Prediction button
if st.button("Predict"):

    # Prepare input
    X = np.array([[radius, texture]])

    # Predict
    prediction = model.predict(X)

    # Display result
    if prediction[0] == 0:

        st.error("Prediction: Malignant")

    else:

        st.success("Prediction: Benign")
