from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)

CORS(app)

# Load trained model
model = joblib.load("model.pkl")

@app.route("/")
def home():
    return "Boston House Price Prediction API Running"

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    features = np.array([[
        data["CRIM"],
        data["ZN"],
        data["INDUS"],
        data["CHAS"],
        data["NOX"],
        data["RM"],
        data["AGE"],
        data["DIS"],
        data["RAD"],
        data["TAX"],
        data["PTRATIO"],
        data["B"],
        data["LSTAT"]
    ]])

    prediction = model.predict(features)

    return jsonify({
        "predicted_price": round(prediction[0], 2)
    })

if __name__ == "__main__":
    app.run(debug=True)