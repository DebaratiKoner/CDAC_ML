
from flask import Flask, request, jsonify, render_template

import pickle

import numpy as np


# Create Flask application
app = Flask(__name__)


# Load trained model
with open("model.pkl", "rb") as file:

    model = pickle.load(file)


# Home page
@app.route("/")
def home():

    return render_template("index.html")


# REST API
@app.route("/predict", methods=["POST"])
def predict():

    # Receive JSON data
    data = request.get_json()

    # Extract values
    radius = float(data["radius"])

    texture = float(data["texture"])

    # Prepare input
    X = np.array([[radius, texture]])

    # Predict
    prediction = model.predict(X)

    # Convert result
    if prediction[0] == 0:

        result = "Malignant"

    else:

        result = "Benign"

    # Return JSON response
    return jsonify({
        "prediction": result
    })


# Run server
if __name__ == "__main__":

    app.run(debug=True)
