from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

# Load trained model
model = joblib.load("lung_cancer_model.pkl")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    features = [
        float(data['SMOKING']),
        float(data['YELLOW_FINGERS']),
        float(data['ANXIETY']),
        float(data['PEER_PRESSURE']),
        float(data['CHRONIC_DISEASE']),
        float(data['FATIGUE']),
        float(data['ALLERGY']),
        float(data['WHEEZING']),
        float(data['ALCOHOL_CONSUMING']),
        float(data['COUGHING']),
        float(data['SHORTNESS_OF_BREATH']),
        float(data['SWALLOWING_DIFFICULTY']),
        float(data['CHEST_PAIN']),
    ]
    prediction = model.predict([features])[0]
    result = "High Risk" if prediction == 1 else "Low Risk"
    return jsonify({'prediction': result})

if __name__ == '__main__':
    app.run(port=5000, debug=True)
