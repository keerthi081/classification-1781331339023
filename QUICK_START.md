# QUICK START GUIDE
## Telecom Customer Churn Prediction Project

---

## ⚡ 5-Minute Setup

### Step 1: Install Dependencies
```bash
cd c:\Users\Sunitha\OneDrive\Desktop\classification
pip install -r requirements.txt
```

### Step 2: Launch Jupyter
```bash
jupyter notebook
```

### Step 3: Open First Notebook
Navigate to `notebooks/01_Data_Loading_and_Preprocessing.ipynb`

---

## 🚀 Execution Workflow

### **Day 1: Understanding the Data**

**Morning Session (1 hour)**
1. Open `01_Data_Loading_and_Preprocessing.ipynb`
2. Run all cells sequentially (Cell → Run All)
3. **Observe:** Dataset shape, data types, missing values
4. **Key Output:** `data/telecom_churn_cleaned.csv`

**Understanding Checklist:**
- [ ] What is the dataset about?
- [ ] How many rows and columns?
- [ ] What data types are present?
- [ ] Are there missing values? How are they handled?

---

### **Day 2: Exploring Patterns**

**Morning Session (1 hour)**
1. Open `02_Exploratory_Data_Analysis.ipynb`
2. Run all cells and study visualizations
3. **Observe:** Feature distributions, churn patterns
4. **Key Output:** Insights about risky customers

**Understanding Checklist:**
- [ ] What is the churn rate?
- [ ] Which features correlate with churn?
- [ ] What makes a customer high-risk?
- [ ] Can you describe a typical churner?

---

### **Day 3: Preparing for ML**

**Morning Session (1 hour)**
1. Open `03_Feature_Engineering.ipynb`
2. Run all cells and understand transformations
3. **Observe:** Encoding process, scaling, train-test split
4. **Key Output:** `data/X_train.npy`, `data/X_test.npy`, etc.

**Understanding Checklist:**
- [ ] What is label encoding?
- [ ] What is one-hot encoding?
- [ ] Why do we scale features?
- [ ] Why split data 80-20?

---

### **Day 4: Building & Comparing Models**

**Morning Session (2 hours)**
1. Open `04_Model_Training_and_Evaluation.ipynb`
2. Run all cells sequentially
3. **Observe:** Model training, evaluation metrics, comparison
4. **Key Output:** `models/best_churn_model.pkl`

**Understanding Checklist:**
- [ ] What is Logistic Regression?
- [ ] What is Decision Tree?
- [ ] What is Random Forest?
- [ ] Which model performed best? Why?
- [ ] What do evaluation metrics mean?

---

### **Day 5: Making Predictions**

**Morning Session (30 minutes)**
1. Run prediction script:
   ```bash
   python scripts/predict_churn.py
   ```
2. Analyze prediction outputs
3. Understand business recommendations

**Understanding Checklist:**
- [ ] How are predictions made?
- [ ] What is confidence score?
- [ ] How would you apply this in business?

---

## 🎯 Learning Path by Role

### **For Data Analyst:**
Focus on: Notebooks 1, 2, README.md
Duration: 2 hours
Key Skills: Data cleaning, EDA, data visualization

### **For Data Scientist:**
Focus on: All notebooks + prediction script
Duration: Full day (8 hours)
Key Skills: Complete ML pipeline

### **For Business Manager:**
Focus on: README.md (Business Insights section) + prediction script demo
Duration: 1 hour
Key Skills: Understanding churn drivers, business implications

### **For ML Engineer:**
Focus on: Notebooks 3, 4 + prediction script + hyperparameter tuning
Duration: Full day
Key Skills: Feature engineering, model optimization, deployment

---

## 📊 Key Metrics to Remember

| Metric | What It Means | Why It Matters |
|--------|---------------|---------------|
| Accuracy | % of correct predictions | Overall correctness |
| Precision | Of predicted churners, how many actually churn? | Avoid false alarms |
| Recall | Of actual churners, how many did we catch? | Don't miss real churners |
| F1 Score | Balance between precision and recall | Best single metric |
| ROC-AUC | Model's discrimination ability | 0.5=random, 1.0=perfect |

---

## 🔍 Debugging Common Issues

### **Issue 1: "No module named 'pandas'"**
```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

### **Issue 2: "FileNotFoundError: data/telecom_churn.csv"**
**Solution:** Run notebook 1 first to generate the sample dataset

### **Issue 3: Model accuracy is suspiciously high (>95%)**
**Problem:** Possible data leakage or overfitting
**Solution:** Check if target variable is in features; use cross-validation

### **Issue 4: Prediction error: "Shape mismatch"**
**Problem:** Preprocessor didn't create same number of features
**Solution:** Ensure one-hot encoding columns match training data

---

## 💡 Discussion Topics for Review

### **Technical Discussion:**
1. Why is feature scaling important?
2. Explain precision vs. recall trade-off
3. When would Random Forest outperform Logistic Regression?
4. How would you handle class imbalance?

### **Business Discussion:**
1. What's the business cost of false positives vs. false negatives?
2. How should we use the confidence scores?
3. Which customer segments need targeted retention?
4. What's ROI of retention program based on predictions?

### **Production Discussion:**
1. How often should we retrain the model?
2. How do we monitor model performance in production?
3. What data quality checks are needed?
4. How would we A/B test retention strategies?

---

## 📝 Notebook Quick Reference

| Notebook | Purpose | Time | Outputs |
|----------|---------|------|---------|
| 01_Preprocessing | Clean and prepare data | 15 min | Cleaned CSV |
| 02_EDA | Understand patterns | 20 min | Visualizations |
| 03_Feature_Eng | Transform for ML | 25 min | Train/test arrays |
| 04_Model_Training | Build & compare models | 60 min | Trained models |

**Total Time:** ~2 hours

---

## 🎓 Concepts Explained Simply

### **What is Classification?**
Predicting which category something belongs to (Churn/No Churn)

### **What is Label Encoding?**
Converting categories to numbers: Male→1, Female→0

### **What is One-Hot Encoding?**
Converting categories to binary columns:
- "DSL" → [1, 0, 0]
- "Fiber" → [0, 1, 0]
- "None" → [0, 0, 1]

### **What is Feature Scaling?**
Bringing all features to same range (mean=0, std=1) so no feature dominates

### **What is Train-Test Split?**
Using 80% of data to train, 20% to test model on unseen data

### **What is Overfitting?**
Model memorizes training data but fails on new data

### **What is Precision?**
"When I predict churn, how often am I right?"

### **What is Recall?**
"Of all the customers who actually churned, how many did I catch?"

---

## 📋 Execution Checklist

- [ ] Installed all packages from requirements.txt
- [ ] Ran notebook 1 - data looks good
- [ ] Ran notebook 2 - understood churn patterns
- [ ] Ran notebook 3 - understood feature engineering
- [ ] Ran notebook 4 - compared models, selected best
- [ ] Ran prediction script - made sample predictions
- [ ] Read README.md completely
- [ ] Can explain the pipeline in own words
- [ ] Ready for project review/training discussion

---

## 🎬 Demo Script for Presentation

**Timing: 10 minutes**

```
1. Introduction (1 min)
   "This is a customer churn prediction system. We predict if customers
    will leave so we can take action before they do."

2. Show Data (2 min)
   Open notebook 1, show:
   - 7,043 customer records
   - 27% churn rate
   - Key features (tenure, charges, contract type)

3. Show Insights (2 min)
   Open notebook 2, show visualizations:
   - Month-to-month contracts have 42% churn
   - New customers more likely to churn
   - Fiber optic users higher risk

4. Show Models (3 min)
   Open notebook 4:
   - Three models trained
   - Random Forest best: 81% accuracy, 0.59 F1 score
   - Show confusion matrix

5. Live Prediction (2 min)
   Run prediction script:
   - Show high-risk customer: 87% likely to churn
   - Show low-risk customer: 15% likely to churn

6. Close (1 min)
   "Model is production-ready. Can predict any customer's churn risk
    with 81% accuracy and 87% confidence."
```

---

## 🌟 Next Steps After Mastering This Project

**Easy Enhancements:**
1. Add cross-validation for better accuracy estimate
2. Implement hyperparameter grid search
3. Add feature importance analysis
4. Create confusion matrix visualization

**Intermediate Enhancements:**
1. Handle class imbalance with SMOTE
2. Add gradient boosting models (XGBoost, LightGBM)
3. Implement model stacking
4. Create prediction confidence visualization

**Advanced Enhancements:**
1. Add SHAP explainability
2. Build Streamlit dashboard
3. Implement MLOps pipeline
4. Add real-time prediction API with FastAPI

---

## 📞 Quick Help

**Q: Which notebook should I start with?**
A: Start with `01_Data_Loading_and_Preprocessing.ipynb`

**Q: How long does the entire project take?**
A: 4-5 hours for complete understanding

**Q: Can I modify the code?**
A: Absolutely! It's educational - experiment and learn!

**Q: What if I get stuck?**
A: Check the detailed comments in notebooks and README.md

**Q: How do I explain this to others?**
A: Use the demo script above and show live predictions

---

**Happy Learning! 🚀**

*Last Updated: June 2026*
