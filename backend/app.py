from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)
CORS(app)

# Load model
try:
    model = joblib.load('model.pkl')
    print("Model loaded successfully")
except Exception as e:
    print(f"Error loading model: {e}")
    print("Model not found or incompatible. Please run train_model.py first.")
    model = None

@app.route('/', methods=['GET'])
def home():
    return "Heart Disease Prediction API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded. Service unavailable.'}), 503
        
    try:
        data = request.json
        print(f"Received data: {data}") # Debug logging
        
        # MAPPING FRONTEND VALUES TO CLEVELAND DATASET FORMAT
        
        # CP: Frontend (0-3) -> Cleveland (1-4)
        # 0:Typical -> 1, 1:Atypical -> 2, 2:Non-anginal -> 3, 3:Asymptomatic -> 4
        cp = float(data.get('cp')) + 1
        
        # Slope: Frontend (0-2) -> Cleveland (1-3)
        # 0:Upsloping -> 1, 1:Flat -> 2, 2:Downsloping -> 3
        slope = float(data.get('slope')) + 1
        
        # Thal: Frontend (0-2) -> Cleveland (3, 6, 7)
        # 0:Normal -> 3, 1:Fixed -> 6, 2:Reversable -> 7
        thal_input = float(data.get('thal'))
        if thal_input == 0:
            thal = 3.0
        elif thal_input == 1:
            thal = 6.0
        else: # 2
            thal = 7.0

        feature_values = [
            float(data.get('age')),
            float(data.get('sex')),
            cp,                         # Mapped
            float(data.get('trestbps')),
            float(data.get('chol')),
            float(data.get('fbs')),
            float(data.get('restecg')),
            float(data.get('thalach')),
            float(data.get('exang')),
            float(data.get('oldpeak')),
            slope,                      # Mapped
            float(data.get('ca')),
            thal                        # Mapped
        ]
        
        print(f"Features for prediction: {feature_values}")
        
        prediction = model.predict([feature_values])[0]
        probability = model.predict_proba([feature_values])[0][1] # prob of class 1
        
        print(f"Prediction: {prediction}, Probability: {probability}")
        
        return jsonify({
            'prediction': int(prediction),
            'probability': float(probability)
        })
        
    except Exception as e:
        print(f"Error during prediction: {e}")
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
