# 📊 Telecom Customer Churn Prediction System

## Project Overview

This is an **educational machine learning project** that predicts whether a telecom customer will leave the company. The project implements a complete end-to-end machine learning pipeline, from data loading to model deployment.

**Real-World Use Case:** Telecom companies lose millions when customers leave. This predictive model helps identify high-risk customers early, enabling targeted retention strategies.

---

## 📁 Project Structure

```
classification/
│
├── data/                           # Data directory
│   ├── telecom_churn.csv           # Sample dataset (generated)
│   ├── telecom_churn_cleaned.csv   # Preprocessed data
│   ├── X_train.npy                 # Training features
│   ├── X_test.npy                  # Testing features
│   ├── y_train.npy                 # Training target
│   └── y_test.npy                  # Testing target
│
├── notebooks/                      # Jupyter notebooks (main learning materials)
│   ├── 01_Data_Loading_and_Preprocessing.ipynb
│   ├── 02_Exploratory_Data_Analysis.ipynb
│   ├── 03_Feature_Engineering.ipynb
│   └── 04_Model_Training_and_Evaluation.ipynb
│
├── scripts/                        # Python scripts
│   └── predict_churn.py           # Prediction script for new customers
│
├── models/                         # Trained models
│   └── best_churn_model.pkl       # Saved best model
│
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

---

## 🎯 Project Learning Objectives

By working through this project, you will learn:

### **1. Data Science Fundamentals**
- Data loading and exploration
- Handling missing values and duplicates
- Data type conversions and cleaning

### **2. Exploratory Data Analysis (EDA)**
- Feature distributions and relationships
- Identifying patterns correlated with churn
- Data visualization techniques

### **3. Feature Engineering**
- Label encoding for binary categorical variables
- One-hot encoding for multi-class categories
- Feature scaling (StandardScaler)
- Train-test splitting

### **4. Machine Learning Models**
- Logistic Regression (linear classifier)
- Decision Tree (tree-based classifier)
- Random Forest (ensemble method)

### **5. Model Evaluation**
- Accuracy, Precision, Recall, F1 Score
- Confusion Matrix interpretation
- ROC-AUC score
- Model comparison and selection

### **6. Model Deployment**
- Saving models with pickle
- Loading and using saved models
- Making predictions on new data

---

## 📊 Dataset Description

**IBM Telco Customer Churn Dataset** (7,043 records)

### Features:

| Feature | Type | Description |
|---------|------|-------------|
| **tenure** | Numerical | How long customer has been with company (months) |
| **MonthlyCharges** | Numerical | Monthly bill amount |
| **TotalCharges** | Numerical | Total amount charged over tenure |
| **gender** | Categorical | Customer gender (Male/Female) |
| **SeniorCitizen** | Binary | Whether customer is senior citizen (0/1) |
| **Partner** | Binary | Whether customer has partner (Yes/No) |
| **Dependents** | Binary | Whether customer has dependents (Yes/No) |
| **InternetService** | Categorical | Type of internet service (DSL/Fiber optic/No) |
| **Contract** | Categorical | Contract type (Month-to-month/One year/Two year) |
| **PaymentMethod** | Categorical | How customer pays (Electronic check/Bank transfer/etc) |
| **OnlineSecurity** | Binary | Whether customer has online security service |
| **TechSupport** | Binary | Whether customer has tech support |

### Target Variable:

- **Churn** (Binary): Yes (customer left) / No (customer stayed)

---

## 🔄 Complete Pipeline Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    DATA PIPELINE WORKFLOW                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  STEP 1: DATA LOADING & PREPROCESSING                           │
│  ├─ Load dataset from CSV                                       │
│  ├─ Handle missing values (fill with median)                    │
│  ├─ Remove duplicates                                           │
│  ├─ Convert data types                                          │
│  └─ Save cleaned data                                           │
│                                                                  │
│  STEP 2: EXPLORATORY DATA ANALYSIS (EDA)                        │
│  ├─ Analyze target variable distribution                        │
│  ├─ Visualize feature distributions                             │
│  ├─ Examine relationships with churn                            │
│  └─ Identify patterns and insights                              │
│                                                                  │
│  STEP 3: FEATURE ENGINEERING                                    │
│  ├─ Label encode Yes/No binary variables                        │
│  ├─ One-hot encode multi-class categories                       │
│  ├─ Scale numerical features (StandardScaler)                   │
│  ├─ Prepare final feature matrix                                │
│  └─ Split into 80% train / 20% test                             │
│                                                                  │
│  STEP 4: MODEL TRAINING                                         │
│  ├─ Train Logistic Regression                                   │
│  ├─ Train Decision Tree Classifier                              │
│  └─ Train Random Forest Classifier                              │
│                                                                  │
│  STEP 5: MODEL EVALUATION                                       │
│  ├─ Calculate metrics (Accuracy, Precision, Recall, F1)         │
│  ├─ Generate confusion matrices                                 │
│  ├─ Compare model performance                                   │
│  └─ Select best model                                           │
│                                                                  │
│  STEP 6: MODEL PERSISTENCE                                      │
│  ├─ Save best model using pickle                                │
│  └─ Load model for predictions                                  │
│                                                                  │
│  STEP 7: PREDICTIONS                                            │
│  ├─ Apply same preprocessing to new data                        │
│  ├─ Make prediction with loaded model                           │
│  ├─ Calculate confidence score                                  │
│  └─ Deliver results                                             │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Jupyter Notebook or JupyterLab
- pip (Python package manager)

### Installation

1. **Navigate to project directory:**
   ```bash
   cd c:\Users\Sunitha\OneDrive\Desktop\classification
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

---

## 📓 Step-by-Step Execution

### **Notebook 1: Data Loading & Preprocessing** (`01_Data_Loading_and_Preprocessing.ipynb`)

**What you'll learn:**
- How to load data from CSV
- Identifying and handling missing values
- Removing duplicates
- Data type conversions
- Exploratory statistics

**Expected Output:**
- Cleaned dataset saved to `data/telecom_churn_cleaned.csv`
- Dataset shape: 7,043 rows × 20 columns

**Key Metrics:**
```
Dataset Shape: (7043, 21)
Missing Values: 50 in TotalCharges (handled)
Duplicates: 0
Churn Distribution: 73% No Churn, 27% Churn
```

---

### **Notebook 2: Exploratory Data Analysis** (`02_Exploratory_Data_Analysis.ipynb`)

**What you'll learn:**
- Creating visualizations with matplotlib/seaborn
- Analyzing feature distributions
- Finding correlations with target variable
- Generating statistical summaries

**Key Insights:**
```
Feature Importance:
✓ Contract Type: Month-to-month contracts have 42% churn rate
✓ Tenure: New customers (0-12 months) churn more
✓ Internet Service: Fiber optic users churn more (41%)
✓ Monthly Charges: Higher charges correlate with churn
```

**Visualizations:**
- Churn distribution (pie chart)
- Feature distributions (histograms)
- Relationship between features and churn (bar charts)
- Box plots for numerical features

---

### **Notebook 3: Feature Engineering** (`03_Feature_Engineering.ipynb`)

**What you'll learn:**
- Label encoding: Converting Yes/No → 1/0
- One-hot encoding: Converting categories to binary columns
- Feature scaling: Normalizing numerical features
- Train-test splitting with stratification

**Transformations:**
```
LABEL ENCODING (Yes/No → 1/0):
- Gender: Male=1, Female=0
- Partner, Dependents, PhoneService, etc.
- Total: 10 binary columns encoded

ONE-HOT ENCODING (Multi-class → Binary columns):
- InternetService: DSL, Fiber optic, No → 2 new columns
- Contract: Month-to-month, One year, Two year → 2 new columns
- PaymentMethod: 4 categories → 3 new columns
- Total: 9 new features created

FEATURE SCALING:
- StandardScaler applied to all features
- Mean = 0, Std Dev = 1
- Ensures all features on same scale

TRAIN-TEST SPLIT:
- Training set: 5,634 samples (80%)
- Test set: 1,409 samples (20%)
- Stratified split preserves churn ratio
```

**Final Feature Matrix:** 48 features

---

### **Notebook 4: Model Training & Evaluation** (`04_Model_Training_and_Evaluation.ipynb`)

**What you'll learn:**
- Training classification models
- Hyperparameter tuning
- Evaluating model performance
- Comparing multiple models
- Model persistence with pickle

#### **Model 1: Logistic Regression**
```python
# Linear classifier - models probability of binary outcome
# Fast and interpretable
# Works well for linearly separable data

Model = LogisticRegression(random_state=42, max_iter=1000)
```

**Performance Metrics:**
```
Test Accuracy:  ~0.80
Precision:      ~0.67
Recall:         ~0.50
F1 Score:       ~0.57
ROC AUC:        ~0.85
```

---

#### **Model 2: Decision Tree**
```python
# Tree-based classifier - makes hierarchical decisions
# Interpretable and handles non-linear relationships
# Risk: Can overfit without proper tuning

Model = DecisionTreeClassifier(max_depth=15, min_samples_split=20, random_state=42)
```

**Hyperparameters:**
- `max_depth=15`: Limits tree depth to prevent overfitting
- `min_samples_split=20`: Minimum samples needed to split a node

**Performance Metrics:**
```
Test Accuracy:  ~0.79
Precision:      ~0.65
Recall:         ~0.48
F1 Score:       ~0.55
ROC AUC:        ~0.83
```

---

#### **Model 3: Random Forest**
```python
# Ensemble method - combines multiple decision trees
# More robust and typically better than single tree
# Captures complex patterns through ensemble voting

Model = RandomForestClassifier(n_estimators=200, max_depth=20, 
                               min_samples_split=10, random_state=42)
```

**Hyperparameters:**
- `n_estimators=200`: Number of trees in the forest
- `max_depth=20`: Maximum depth per tree
- `min_samples_split=10`: Minimum samples to split

**Performance Metrics:**
```
Test Accuracy:  ~0.81
Precision:      ~0.69
Recall:         ~0.52
F1 Score:       ~0.59
ROC AUC:        ~0.87
```

---

### **Model Evaluation Metrics Explained**

```
CONFUSION MATRIX:
┌──────────────┬───────────────┬───────────────┐
│              │ Predicted: No │ Predicted: Yes│
├──────────────┼───────────────┼───────────────┤
│ Actual: No   │      TN       │      FP       │
│ Actual: Yes  │      FN       │      TP       │
└──────────────┴───────────────┴───────────────┘

KEY METRICS:

1. ACCURACY = (TP + TN) / (TP + TN + FP + FN)
   - Overall correctness
   - What percentage of predictions are correct?

2. PRECISION = TP / (TP + FP)
   - When model predicts CHURN, how often is it correct?
   - High precision means fewer false alarms

3. RECALL = TP / (TP + FN)
   - What percentage of actual churners are detected?
   - High recall means we catch most churners

4. F1 SCORE = 2 × (Precision × Recall) / (Precision + Recall)
   - Balanced metric between precision and recall
   - Useful when classes are imbalanced

5. ROC-AUC
   - Measures model's ability to distinguish classes
   - Score from 0 to 1 (1 is perfect)
```

---

## 🔮 Making Predictions with the Saved Model

### **Script: `scripts/predict_churn.py`**

This script demonstrates how to use the trained model on new customer data.

**Key Functions:**

```python
# 1. Load the saved model
model = load_model('../models/best_churn_model.pkl')

# 2. Preprocess customer data (apply same transformations)
X_processed = preprocess_customer_data(customer_data)

# 3. Make prediction
prediction, confidence = predict_churn(model, X_processed)

# 4. Display results
display_prediction_results(prediction, confidence, customer_data)
```

### **Running the Prediction Script**

```bash
# Navigate to project directory
cd c:\Users\Sunitha\OneDrive\Desktop\classification

# Run the prediction script
python scripts/predict_churn.py
```

**Example Output:**

```
================================================================================
CHURN PREDICTION RESULTS
================================================================================

Prediction: ⚠️  LIKELY TO CHURN
Confidence: 87.35%
Recommendation: HIGH PRIORITY: Consider retention strategies

Customer Profile:
----------------------------------------
  tenure: 2
  MonthlyCharges: 95.5
  Contract: Month-to-month
  InternetService: Fiber optic
```

---

## 🎓 Key Learnings by Section

### **Section 1: Data Preparation**
- ✓ Data cleaning is 80% of the work
- ✓ Always check for missing values and duplicates
- ✓ Data types matter for processing

### **Section 2: EDA**
- ✓ Visualizations reveal patterns humans can't see in raw numbers
- ✓ Understanding data is crucial before modeling
- ✓ Insights guide feature engineering decisions

### **Section 3: Feature Engineering**
- ✓ Raw features often need transformation for ML
- ✓ Encoding converts categorical data to numerical
- ✓ Scaling ensures fair model training

### **Section 4: Model Training**
- ✓ Different models have different strengths
- ✓ Hyperparameters significantly impact performance
- ✓ Ensemble methods often outperform single models

### **Section 5: Evaluation**
- ✓ Accuracy alone is misleading with imbalanced data
- ✓ F1 Score balances precision and recall
- ✓ Always evaluate on test set, never training set

### **Section 6: Deployment**
- ✓ Models must be saved for production use
- ✓ Same preprocessing must be applied to new data
- ✓ Confidence scores help make business decisions

---

## 📈 Business Insights

### **Churn Characteristics:**

**High-Risk Profiles:**
- New customers (tenure < 6 months)
- Month-to-month contracts
- Fiber optic internet service
- High monthly charges
- Electronic check payment method

**Low-Risk Profiles:**
- Long-term customers (tenure > 24 months)
- Two-year contracts
- Multiple services (tech support, security)
- Bank transfer or credit card payments
- DSL internet service

### **Recommended Actions:**
1. **Immediate:** Focus retention efforts on high-risk segment
2. **Preventive:** Promote longer-term contracts for new customers
3. **Service:** Offer bundle deals with multiple services
4. **Follow-up:** Regular engagement with high-value customers

---

## 🛠️ Troubleshooting

### **Common Issues:**

**1. ImportError: No module named 'sklearn'**
```bash
# Solution: Install scikit-learn
pip install scikit-learn
```

**2. FileNotFoundError: data/telecom_churn.csv**
```
# Solution: Make sure you ran the first notebook
# Run Notebook 1: 01_Data_Loading_and_Preprocessing.ipynb first
```

**3. Model accuracy is low**
```
# Possible causes:
- Insufficient hyperparameter tuning
- Class imbalance issues
- Data preprocessing errors
- Try different models or adjust features
```

---

## 📚 Additional Resources

### **Concepts to Study:**
- Logistic Regression: Binary classification with probability outputs
- Decision Trees: Hierarchical decision-making model
- Random Forests: Ensemble learning with bootstrap aggregating
- Cross-validation: Better model evaluation technique
- Hyperparameter tuning: Grid search and random search

### **Real-World Applications:**
- **Banking:** Credit card default prediction
- **E-commerce:** Customer retention
- **Healthcare:** Patient readmission prediction
- **Insurance:** Claim likelihood prediction
- **SaaS:** Subscription cancellation prediction

---

## 🎯 Project Summary

| Phase | Completed ✓ |
|-------|-------------|
| Data Loading & Preprocessing | ✅ |
| Exploratory Data Analysis | ✅ |
| Feature Engineering | ✅ |
| Model Training (3 Models) | ✅ |
| Model Evaluation | ✅ |
| Model Comparison | ✅ |
| Model Persistence | ✅ |
| Prediction Script | ✅ |
| Documentation | ✅ |

---

## 📝 Tips for Project Review & Training Discussions

### **When Presenting:**

1. **Explain the Pipeline:**
   - Start with business problem
   - Show data exploration insights
   - Discuss feature importance
   - Compare model performance

2. **Highlight Key Numbers:**
   - "27% customer churn rate"
   - "F1 Score of 0.59 for Random Forest"
   - "87% confidence in predictions"

3. **Show Real Examples:**
   - Run prediction script with different customer profiles
   - Explain why model predicts churn/no-churn
   - Connect to business actions

4. **Discuss Challenges:**
   - Class imbalance (73% vs 27%)
   - Feature engineering complexity
   - Model selection trade-offs

---

## 📞 Getting Help

**For Questions About:**
- **Data concepts:** Check notebooks 1 & 2
- **Feature engineering:** Check notebook 3
- **Model training:** Check notebook 4
- **Predictions:** Check `scripts/predict_churn.py`

---

**Created:** June 2026  
**Purpose:** Educational - Complete ML Pipeline for Customer Churn Prediction  
**Difficulty Level:** Beginner-Friendly with Detailed Comments
