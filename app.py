from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    # Get form values
    area = float(request.form["area"])
    bedrooms = float(request.form["bedrooms"])
    age = float(request.form["age"])

    # Make prediction
    prediction = model.predict([[area, bedrooms, age]])

    result = int(prediction[0])

    # Send result back to HTML
    return render_template(
        "index.html",
        prediction_text=f"Predicted House Price: ${result}"
    )

if __name__ == "__main__":
    app.run(debug=True)