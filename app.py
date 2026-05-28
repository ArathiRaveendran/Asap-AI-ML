from flask import Flask, request, jsonify, render_template
import numpy as np
import joblib

app = Flask(__name__)

# Load model
model = joblib.load("rf_model.pkl")
scaler = joblib.load("scaler.pkl")

# Home page
@app.route('/')
def home():
    return render_template("index.html")

# Prediction API
@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    features = np.array([[
        data['income'],
        data['houseage'],
        data['rooms'],
        data['bedrooms'],
        data['population'],
        data['occupancy'],
        data['latitude'],
        data['longitude']
    ]])

    features = scaler.transform(features)
    prediction = model.predict(features)[0]

    inr = prediction * 100000 * 83

    return jsonify({
        "inr": round(inr, 2)
    })

if __name__ == "__main__":
    app.run(debug=True)