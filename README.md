# 💳 Credit Risk Prediction System

An end-to-end Credit Risk Prediction System developed using **Python, SQL, SQLite, Machine Learning, and Data Analytics**.

The project simulates a real-world banking loan approval workflow by generating synthetic customer data, performing portfolio analytics, training machine learning models, and predicting customer credit risk.

---

# 🚀 Features

- Generate a realistic synthetic loan dataset (10,000+ customers)
- Store customer data in SQLite database
- Perform SQL-based portfolio analytics
- Generate analytical reports and charts
- Train Machine Learning models for credit risk prediction
- Compare Logistic Regression and Random Forest models
- Save trained models for future prediction
- Predict loan default probability for new customers
- Automated reporting and visualization

---

# 🛠 Technology Stack

| Category | Technologies |
|-----------|--------------|
| Programming | Python |
| Database | SQLite |
| Query Language | SQL |
| Machine Learning | Scikit-learn |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib |
| Model Persistence | Joblib |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```
Credit-Risk-Prediction-System

│
├── data/
│ └── loan_data.csv
│
├── database/
│ └── credit_risk.db
│
├── models/
│ ├── credit_risk_model.pkl
│ ├── scaler.pkl
│ └── label_encoders.pkl
│
├── output/
│ ├── charts/
│ └── reports/
│
├── python/
│ ├── generate_dataset.py
│ ├── import_data.py
│ ├── preprocess.py
│ ├── analysis.py
│ ├── train_model.py
│ └── predict.py
│
├── sql/
│ ├── schema.sql
│ └── analysis_queries.sql
│
├── README.md
├── requirements.txt
└── .gitignore
```

---


# 🏗️ System Architecture

```mermaid
flowchart TD

A[Generate Synthetic Dataset] --> B[loan_data.csv]

B --> C[SQLite Database]

C --> D[SQL Analytics]

D --> E[Reports & Charts]

C --> F[Data Preprocessing]

F --> G[Feature Encoding]

G --> H[Train/Test Split]

H --> I[Machine Learning Models]

I --> J[Logistic Regression]

I --> K[Random Forest]

J --> L[Model Evaluation]

K --> L

L --> M[Best Model Saved]

M --> N[Credit Risk Prediction]

N --> O[Risk Category]

N --> P[Loan Recommendation]
```

---

# 📊 Analytics

The project automatically generates:

- Portfolio Summary
- Loan Status Distribution
- Occupation-wise Analysis
- Credit Score Segmentation
- Feature Importance
- Confusion Matrix

# 📷 Project Screenshots

## Loan Status Distribution

![Loan Status Distribution](assets/loan_status_distribution.png)

---

## Occupation-wise Default Analysis

![Occupation-wise Default Analysis](assets/occupation_defaults.png)

---

## Credit Score Segmentation

![Credit Score Segmentation](assets/credit_score_segments.png)

---

## Confusion Matrix

![Confusion Matrix](assets/confusion_matrix.png)

---

## Feature Importance

![Feature Importance](assets/feature_importance.png)

Generated reports are stored inside:

```
output/reports/
```

Generated charts are stored inside:

```
output/charts/
```

---

# 🤖 Machine Learning Models

The following classification algorithms are implemented:

- Logistic Regression
- Random Forest Classifier

Evaluation Metrics:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC AUC Score

The best-performing model is automatically saved for prediction.

---

# 💡 Sample Prediction

```
CREDIT RISK ANALYSIS REPORT

Probability of Default : 67%

Risk Category : MEDIUM

Recommendation :

Further financial verification recommended.
```

---

# ▶️ How to Run

### Clone Repository

```bash
git clone <repository-url>
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Generate Dataset

```bash
python python/generate_dataset.py
```

### Import into SQLite

```bash
python python/import_data.py
```

### Generate Analytics

```bash
python python/analysis.py
```

### Train Models

```bash
python python/train_model.py
```

### Predict Credit Risk

```bash
python python/predict.py
```

---

# 📈 Future Improvements

- Deploy the application on Streamlit Community Cloud or Render.
- Integrate with a real-world banking or financial dataset.
- Add Explainable AI (SHAP/LIME) to explain model predictions.
- Implement user authentication and role-based access.
- Store prediction history in the SQLite database.
- Expose the prediction model through a REST API using FastAPI.
- Add Docker support for easy deployment.
- Enable batch prediction using CSV file uploads.

---

# 👨‍💻 Author

**Karthik Prabhu**

Computer Science Engineer

Python | SQL | Machine Learning | Data Analytics | Software Development
