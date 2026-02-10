from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import json
import numpy as np

app = Flask(__name__)
CORS(app)

print("Starting Flask app...")

# ===============================
# Load ML model
# ===============================
try:
    with open("banglore_home_prices_model.pickle", "rb") as f:
        model = pickle.load(f)
    print("Model loaded successfully")
except Exception as e:
    print("❌ Error loading model:", e)
    raise e

# ===============================
# Load column names
# ===============================
try:
    with open("columns.json", "r") as f:
        data_columns = json.load(f)["data_columns"]
    print("Columns loaded successfully")
except Exception as e:
    print("❌ Error loading columns:", e)
    raise e


# ===============================
# Routes
# ===============================

@app.route("/")
def home():
    return "Bangalore House Price Prediction API is running"


@app.route("/get_locations", methods=["GET"])
def get_locations():
    # first 3 columns are sqft, bath, bhk
    locations = data_columns[3:]
    return jsonify({
        "locations": locations
    })


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    location = data.get("location")
    total_sqft = float(data.get("total_sqft"))
    bath = int(data.get("bath"))
    bhk = int(data.get("bhk"))

    # create input vector
    x = np.zeros(len(data_columns))
    x[0] = total_sqft
    x[1] = bath
    x[2] = bhk

    if location in data_columns:
        loc_index = data_columns.index(location)
        x[loc_index] = 1

    price = model.predict([x])[0]

    return jsonify({
        "predicted_price_lakh": round(price, 2)
    })


# ===============================
# Start server
# ===============================
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
