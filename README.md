# Heart Disease Prediction App

A full-stack AI-powered application to predict heart disease risk based on clinical parameters.

## Prerequisites

- **Python** (v3.8 or higher)
- **Node.js** (v16 or higher)
- **VS Code** (recommended IDE)

## Project Structure

- `backend/`: Flask API (Python)
- `frontend/`: React + Vite Application (JavaScript)

---

## 🚀 Setup Instructions

### 1. Backend Setup (Flask)

1.  Open **VS Code**.
2.  Open a terminal (`Ctrl + ~`) and navigate to the `backend` folder:
    ```bash
    cd backend
    ```
3.  (Optional but recommended) Create a virtual environment:
    ```bash
    python -m venv venv
    ```
    - Activate it:
        - Windows: `venv\Scripts\activate`
        - Mac/Linux: `source venv/bin/activate`
4.  Install dependencies:
    ```bash
    pip install flask flask-cors scikit-learn pandas numpy joblib
    ```
5.  Train the AI model (if `model.pkl` is missing):
    ```bash
    python train_model.py
    ```
6.  Start the Backend Server:
    ```bash
    python app.py
    ```
    - The server will run at `http://127.0.0.1:5000/`.

---

### 2. Frontend Setup (React)

1.  Open a **new** terminal instance (split terminal or new tab).
2.  Navigate to the `frontend` folder:
    ```bash
    cd frontend
    ```
3.  Install dependencies:
    ```bash
    npm install
    ```
4.  Start the Development Server:
    ```bash
    npm run dev
    ```
    - The application will open at `http://localhost:5173/` (or similar).

---

## 🩺 Usage

1.  Open the frontend URL in your browser.
2.  Click **"Start Analysis"**.
3.  Fill in the clinical details (Age, Cholesterol, BP, etc.).
4.  Click **"Generate Prediction"**.
5.  View your Risk Assessment and Confidence Score.

---

## 👥 Team

**Final Year Project** developed by:
- Shatakshi Bhushan
- Jayshree Jain
- Swayam Jain
- Chayonika Aich
- Syed Aakif Sultan
