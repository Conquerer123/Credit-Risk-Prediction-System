import pandas as pd
import numpy as np

# Ensure reproducibility
np.random.seed(42)

NUM_RECORDS = 10000

customer_id = np.arange(1001, 1001 + NUM_RECORDS)

age = np.random.randint(21, 61, NUM_RECORDS)

occupation = np.random.choice(
    ["Salaried", "Self-Employed", "Business"],
    NUM_RECORDS,
    p=[0.6, 0.25, 0.15]
)

annual_income = np.random.randint(250000, 2500000, NUM_RECORDS)

credit_score = np.random.randint(300, 901, NUM_RECORDS)

existing_loan = np.random.choice(
    ["Yes", "No"],
    NUM_RECORDS,
    p=[0.55, 0.45]
)

dependents = np.random.randint(0, 5, NUM_RECORDS)

loan_amount = np.random.randint(50000, 3000000, NUM_RECORDS)

loan_term = np.random.choice(
    [12, 24, 36, 48, 60, 84, 120, 180, 240],
    NUM_RECORDS
)

interest_rate = np.round(
    np.random.uniform(7.0, 18.0, NUM_RECORDS),
    2
)

missed_payments = np.random.randint(0, 7, NUM_RECORDS)

previous_default = np.random.choice(
    ["Yes", "No"],
    NUM_RECORDS,
    p=[0.12, 0.88]
)

dti_ratio = np.round(
    np.random.uniform(10, 70, NUM_RECORDS),
    2
)

# -----------------------------
# Determine Loan Status
# -----------------------------

risk_score = np.zeros(NUM_RECORDS)

risk_score += (credit_score < 600) * 3
risk_score += (annual_income < 500000) * 2
risk_score += (missed_payments >= 3) * 3
risk_score += (previous_default == "Yes") * 4
risk_score += (dti_ratio > 45) * 2
risk_score += (loan_amount > 1500000) * 1

loan_status = np.where(risk_score >= 6, "Yes", "No")

df = pd.DataFrame({
    "Customer_ID": customer_id,
    "Age": age,
    "Occupation": occupation,
    "Annual_Income": annual_income,
    "Credit_Score": credit_score,
    "Existing_Loan": existing_loan,
    "Dependents": dependents,
    "Loan_Amount": loan_amount,
    "Loan_Term": loan_term,
    "Interest_Rate": interest_rate,
    "Missed_Payments": missed_payments,
    "Previous_Default": previous_default,
    "DTI_Ratio": dti_ratio,
    "Loan_Status": loan_status
})

df.to_csv("data/loan_data.csv", index=False)

print("Dataset generated successfully!")
print(df.head())
print(f"\nTotal Records: {len(df)}")