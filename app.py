from flask import Flask, request, jsonify
import pickle

# Create Flask app
app = Flask(__name__)

# Load trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Home route
@app.route("/")
def home():
    return "House Price Prediction API Running"

# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    # Get JSON data
    data = request.json

    # Extract values
    area = data["area"]
    bedrooms = data["bedrooms"]
    age = data["age"]

    # Make prediction
    prediction = model.predict([[area, bedrooms, age]])

    # Return JSON response
    return jsonify({
        "area": area,
        "bedrooms": bedrooms,
        "age": age,
        "predicted_price": int(prediction[0])
    })

# Run server
if __name__ == "__main__":
    app.run(debug=True)