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
except:
    print("Model not found. Please run train_model.py first.")
    model = None

@app.route('/', methods=['GET'])
def home():
    return "Heart Disease Prediction API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500
        
    try:
        data = request.json
        # Expecting a list of features corresponding to the training columns
        # age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal
        
        # Creating dataframe to ensure column names match if needed by pipeline, 
        # though RF usually just takes array if trained on array. 
        # But we trained on DF, so let's stick to array for simplicity or reconstruct DF if we want to be safe.
        # Here we just use list values.
        
        feature_values = [
            float(data.get('age')),
            float(data.get('sex')),
            float(data.get('cp')),
            float(data.get('trestbps')),
            float(data.get('chol')),
            float(data.get('fbs')),
            float(data.get('restecg')),
            float(data.get('thalach')),
            float(data.get('exang')),
            float(data.get('oldpeak')),
            float(data.get('slope')),
            float(data.get('ca')),
            float(data.get('thal'))
        ]
        
        prediction = model.predict([feature_values])[0]
        probability = model.predict_proba([feature_values])[0][1] # prob of class 1
        
        return jsonify({
            'prediction': int(prediction),
            'probability': float(probability)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
