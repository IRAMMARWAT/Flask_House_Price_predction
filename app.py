"""
Main Flask Application for House Price Prediction
"""
from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

# 1. CREATE THE APP FIRST
app = Flask(__name__)

# Global model variable
model = None
scaler = None
label_encoders = {}

# 2. ADD ROUTES AFTER APP IS CREATED

@app.route('/')
def home():
    """Simple homepage to test"""
    return """
    <h1>House Price Prediction App</h1>
    <p>Flask server is running successfully!</p>
    <p>Visit <a href="/test">/test</a> for a simple test</p>
    <p>Visit <a href="/predict">/predict</a> for prediction page</p>
    """

@app.route('/test')
def test_route():
    return "✅ Flask is working! Server is running correctly."

# 3. KEEP YOUR EXISTING FUNCTIONS (but fix indentation)

def create_sample_data():
    """Create sample housing data if none exists"""
    np.random.seed(42)
    n_samples = 300

    data = {
        'area': np.random.randint(800, 4000, n_samples),
        'bedrooms': np.random.randint(1, 6, n_samples),
        'bathrooms': np.random.randint(1, 5, n_samples),
        'stories': np.random.randint(1, 4, n_samples),
        'mainroad': np.random.choice(['yes', 'no'], n_samples),
        'guestroom': np.random.choice(['yes', 'no'], n_samples),
        # Add the rest of your create_sample_data function here
    }
    # Return or process the data
    return pd.DataFrame(data)

# Add the rest of your original code here...
# Make sure all @app.route() decorators come AFTER app = Flask(__name__)

# 4. ADD THIS AT THE BOTTOM
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')