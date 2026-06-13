"""
TELECOM CUSTOMER CHURN PREDICTION - PREDICTION SCRIPT
======================================================

This script demonstrates how to use the trained model to make predictions
on new customer data.

Author: ML Team
Date: 2026
Purpose: Educational - Predict customer churn for new customers
"""

import pickle
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

# ============================================================================
# STEP 1: LOAD THE SAVED MODEL
# ============================================================================
def load_model(model_path):
    """
    Load a saved model from pickle file.
    
    Parameters:
    -----------
    model_path : str
        Path to the pickled model file
    
    Returns:
    --------
    model : sklearn classifier
        The loaded machine learning model
    """
    print("Loading saved model...")
    with open(model_path, 'rb') as file:
        model = pickle.load(file)
    print("✓ Model loaded successfully!")
    return model


# ============================================================================
# STEP 2: PREPROCESS NEW CUSTOMER DATA
# ============================================================================
def preprocess_customer_data(customer_data):
    """
    Preprocess new customer data to match training data format.
    
    This function applies the same transformations as in the training pipeline:
    1. Label encoding for binary variables
    2. One-hot encoding for categorical variables
    3. Feature scaling
    
    Parameters:
    -----------
    customer_data : dict or DataFrame
        New customer information with the same features as training data
    
    Returns:
    --------
    X_processed : np.array
        Preprocessed features ready for model prediction
    """
    
    # Convert dict to DataFrame if needed
    if isinstance(customer_data, dict):
        df_customer = pd.DataFrame([customer_data])
    else:
        df_customer = customer_data.copy()
    
    print("\nPreprocessing customer data...")
    
    # -----------------------------------------------------------------------
    # Label Encoding: Convert Yes/No to 1/0
    # -----------------------------------------------------------------------
    binary_cols = ['Partner', 'Dependents', 'PhoneService', 'PaperlessBilling',
                   'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport']
    
    for col in binary_cols:
        if col in df_customer.columns:
            df_customer[col] = (df_customer[col] == 'Yes').astype(int)
    
    # Gender: Male=1, Female=0
    if 'gender' in df_customer.columns:
        df_customer['gender'] = (df_customer['gender'] == 'Male').astype(int)
    
    print("✓ Label encoding applied")
    
    # -----------------------------------------------------------------------
    # One-Hot Encoding: Convert multi-class categories to binary columns
    # -----------------------------------------------------------------------
    multiclass_cols = ['InternetService', 'Contract', 'PaymentMethod']
    df_customer = pd.get_dummies(df_customer, columns=multiclass_cols, drop_first=True)
    
    print("✓ One-hot encoding applied")
    
    # -----------------------------------------------------------------------
    # Feature Scaling: Normalize numerical features
    # -----------------------------------------------------------------------
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df_customer)
    
    print("✓ Feature scaling applied")
    
    return X_scaled


# ============================================================================
# STEP 3: MAKE PREDICTIONS
# ============================================================================
def predict_churn(model, X_processed):
    """
    Make churn predictions using the trained model.
    
    Parameters:
    -----------
    model : sklearn classifier
        Trained model
    X_processed : np.array
        Preprocessed features
    
    Returns:
    --------
    prediction : int
        0 = No Churn, 1 = Churn
    probability : float
        Confidence score for the prediction
    """
    
    print("\nMaking prediction...")
    
    # Get prediction
    prediction = model.predict(X_processed)[0]
    
    # Get prediction probability
    prediction_proba = model.predict_proba(X_processed)[0]
    confidence = max(prediction_proba) * 100
    
    print("✓ Prediction completed!")
    
    return prediction, confidence


# ============================================================================
# STEP 4: DISPLAY RESULTS
# ============================================================================
def display_prediction_results(prediction, confidence, customer_info):
    """
    Display prediction results in a user-friendly format.
    
    Parameters:
    -----------
    prediction : int
        0 = No Churn, 1 = Churn
    confidence : float
        Confidence percentage
    customer_info : dict
        Customer information for context
    """
    
    print("\n" + "=" * 80)
    print("CHURN PREDICTION RESULTS")
    print("=" * 80)
    
    # Prediction interpretation
    if prediction == 1:
        churn_status = "⚠️  LIKELY TO CHURN"
        recommendation = "HIGH PRIORITY: Consider retention strategies"
    else:
        churn_status = "✓ UNLIKELY TO CHURN"
        recommendation = "SAFE: Customer appears loyal"
    
    print(f"\nPrediction: {churn_status}")
    print(f"Confidence: {confidence:.2f}%")
    print(f"Recommendation: {recommendation}")
    
    # Display customer information
    if customer_info:
        print(f"\nCustomer Profile:")
        print("-" * 40)
        for key, value in customer_info.items():
            print(f"  {key}: {value}")
    
    print("\n" + "=" * 80)


# ============================================================================
# MAIN PREDICTION FUNCTION
# ============================================================================
def predict_customer_churn(customer_data, model_path='../models/best_churn_model.pkl'):
    """
    Complete pipeline: Load model → Preprocess data → Predict → Display results
    
    Parameters:
    -----------
    customer_data : dict or DataFrame
        New customer information
    model_path : str
        Path to saved model
    
    Returns:
    --------
    result : dict
        Contains prediction, confidence, and status
    """
    
    # Load model
    model = load_model(model_path)
    
    # Preprocess data
    X_processed = preprocess_customer_data(customer_data)
    
    # Make prediction
    prediction, confidence = predict_churn(model, X_processed)
    
    # Display results
    display_prediction_results(prediction, confidence, customer_data)
    
    # Return structured result
    result = {
        'prediction': prediction,
        'churn_status': 'CHURN' if prediction == 1 else 'NO CHURN',
        'confidence': confidence
    }
    
    return result


# ============================================================================
# EXAMPLE USAGE
# ============================================================================
if __name__ == "__main__":
    
    print("\n" + "=" * 80)
    print("TELECOM CUSTOMER CHURN PREDICTION - EXAMPLE PREDICTIONS")
    print("=" * 80)
    
    # Example Customer 1: Likely to churn (high-risk profile)
    customer_1 = {
        'gender': 'Male',
        'SeniorCitizen': 0,
        'Partner': 'No',
        'Dependents': 'No',
        'tenure': 2,  # New customer (2 months)
        'PhoneService': 'Yes',
        'InternetService': 'Fiber optic',
        'OnlineSecurity': 'No',
        'OnlineBackup': 'No',
        'DeviceProtection': 'No',
        'TechSupport': 'No',
        'Contract': 'Month-to-month',  # High-risk contract type
        'PaperlessBilling': 'Yes',
        'PaymentMethod': 'Electronic check',
        'MonthlyCharges': 95.5,
        'TotalCharges': 191.0
    }
    
    print("\n\nCUSTOMER 1 PREDICTION:")
    print("-" * 80)
    result_1 = predict_customer_churn(customer_1)
    
    # Example Customer 2: Unlikely to churn (stable profile)
    customer_2 = {
        'gender': 'Female',
        'SeniorCitizen': 0,
        'Partner': 'Yes',
        'Dependents': 'Yes',
        'tenure': 48,  # Long-term customer (4 years)
        'PhoneService': 'Yes',
        'InternetService': 'DSL',
        'OnlineSecurity': 'Yes',
        'OnlineBackup': 'Yes',
        'DeviceProtection': 'Yes',
        'TechSupport': 'Yes',
        'Contract': 'Two year',  # Low-risk contract type
        'PaperlessBilling': 'No',
        'PaymentMethod': 'Bank transfer',
        'MonthlyCharges': 65.5,
        'TotalCharges': 3144.0
    }
    
    print("\n\nCUSTOMER 2 PREDICTION:")
    print("-" * 80)
    result_2 = predict_customer_churn(customer_2)
    
    # Example Customer 3: Borderline case
    customer_3 = {
        'gender': 'Male',
        'SeniorCitizen': 1,
        'Partner': 'Yes',
        'Dependents': 'No',
        'tenure': 15,
        'PhoneService': 'No',
        'InternetService': 'Fiber optic',
        'OnlineSecurity': 'No',
        'OnlineBackup': 'No',
        'DeviceProtection': 'Yes',
        'TechSupport': 'No',
        'Contract': 'One year',
        'PaperlessBilling': 'Yes',
        'PaymentMethod': 'Credit card',
        'MonthlyCharges': 72.5,
        'TotalCharges': 1087.5
    }
    
    print("\n\nCUSTOMER 3 PREDICTION:")
    print("-" * 80)
    result_3 = predict_customer_churn(customer_3)
    
    print("\n" + "=" * 80)
    print("BATCH PREDICTION SUMMARY")
    print("=" * 80)
    print(f"Customer 1: {result_1['churn_status']} ({result_1['confidence']:.2f}%)")
    print(f"Customer 2: {result_2['churn_status']} ({result_2['confidence']:.2f}%)")
    print(f"Customer 3: {result_3['churn_status']} ({result_3['confidence']:.2f}%)")
    print("=" * 80)
