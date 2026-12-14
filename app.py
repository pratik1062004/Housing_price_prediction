from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model
model = joblib.load("house_price_model.pkl")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    area = float(request.form['area'])
    bedrooms = int(request.form['bedrooms'])
    location = int(request.form['location'])

    features = np.array([[area, bedrooms, location]])
    prediction = model.predict(features)

    output = round(prediction[0], 2)

    return render_template(
        'index.html',
        prediction_text=f"Estimated House Price: ₹ {output}"
    )

if __name__ == "__main__":
    app.run(debug=True)
