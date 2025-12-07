import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Generate synthetic heart disease data
# Features compatible with standard datasets (like Cleveland) for realism in the UI
# 1. age
# 2. sex (1 = male; 0 = female)
# 3. cp (chest pain type: 0-3)
# 4. trestbps (resting blood pressure)
# 5. chol (serum cholestoral in mg/dl)
# 6. fbs (fasting blood sugar > 120 mg/dl) (1 = true; 0 = false)
# 7. restecg (resting electrocardiographic results)
# 8. thalach (maximum heart rate achieved)
# 9. exang (exercise induced angina) (1 = yes; 0 = no)
# 10. oldpeak (ST depression induced by exercise relative to rest)
# 11. slope (the slope of the peak exercise ST segment)
# 12. ca (number of major vessels (0-3) colored by flourosopy)
# 13. thal (0 = normal; 1 = fixed defect; 2 = reversable defect)

def generate_data(n_samples=1000):
    np.random.seed(42)
    data = {
        'age': np.random.randint(29, 77, n_samples),
        'sex': np.random.randint(0, 2, n_samples),
        'cp': np.random.randint(0, 4, n_samples),
        'trestbps': np.random.randint(94, 200, n_samples),
        'chol': np.random.randint(126, 564, n_samples),
        'fbs': np.random.randint(0, 2, n_samples),
        'restecg': np.random.randint(0, 3, n_samples),
        'thalach': np.random.randint(71, 202, n_samples),
        'exang': np.random.randint(0, 2, n_samples),
        'oldpeak': np.random.uniform(0, 6.2, n_samples),
        'slope': np.random.randint(0, 3, n_samples),
        'ca': np.random.randint(0, 4, n_samples),
        'thal': np.random.randint(0, 3, n_samples)
    }
    
    df = pd.DataFrame(data)
    
    # Simple logic to create a "target" with some correlation 
    # (Just for demo purposes so the model actually learns something)
    # Higher age, higher chol, higher cp, exang -> higher chance of heart disease (1)
    
    score = (df['age'] / 80) + \
            (df['sex'] * 0.2) + \
            (df['cp'] * 0.3) + \
            (df['chol'] / 600) + \
            (df['exang'] * 0.5) + \
            (df['oldpeak'] / 5) - \
            (df['thalach'] / 250)
            
    # Normalize and threshold
    df['target'] = (score > 1.8).astype(int) 
    
    return df

if __name__ == "__main__":
    print("Generating synthetic data...")
    df = generate_data()
    X = df.drop('target', axis=1)
    y = df['target']
    
    print("Training Random Forest Classifier...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    y_pred = clf.predict(X_test)
    print(f"Model Accuracy: {accuracy_score(y_test, y_pred):.2f}")
    
    print("Saving model to model.pkl...")
    joblib.dump(clf, 'model.pkl')
    print("Done.")
