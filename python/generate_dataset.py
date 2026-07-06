import pandas as pd
import numpy as np

np.random.seed(42)

NUM_RECORDS = 10000

# -----------------------------
# Customer ID
# -----------------------------

customer_id = np.arange(1001, 1001 + NUM_RECORDS)

# -----------------------------
# Age
# -----------------------------

age = np.random.randint(21, 61, NUM_RECORDS)

# -----------------------------
# Occupation
# -----------------------------

occupation = np.random.choice(
    ["Salaried", "Self-Employed", "Business"],
    NUM_RECORDS,
    p=[0.60, 0.25, 0.15]
)

# -----------------------------
# Income based on occupation
# -----------------------------

annual_income = []

for occ in occupation:

    if occ == "Salaried":
        income = np.random.normal(1100000, 350000)

    elif occ == "Self-Employed":
        income = np.random.normal(1400000, 500000)

    else:
        income = np.random.normal(1700000, 700000)

    income = np.clip(income, 250000, 3000000)

    annual_income.append(int(income))

annual_income = np.array(annual_income)

# -----------------------------
# Existing Loan
# -----------------------------

existing_loan = np.random.choice(
    ["Yes", "No"],
    NUM_RECORDS,
    p=[0.55, 0.45]
)

# -----------------------------
# Dependents
# -----------------------------

dependents = np.random.choice(
    [0,1,2,3,4],
    NUM_RECORDS,
    p=[0.15,0.30,0.30,0.18,0.07]
)

# -----------------------------
# Previous Default
# -----------------------------

previous_default = np.random.choice(
    ["Yes","No"],
    NUM_RECORDS,
    p=[0.10,0.90]
)

# -----------------------------
# Missed Payments
# -----------------------------

missed_payments = np.random.poisson(1.2, NUM_RECORDS)

missed_payments = np.clip(missed_payments,0,8)

# -----------------------------
# Credit Score
# -----------------------------

credit_score = []

for i in range(NUM_RECORDS):

    score = np.random.normal(700,60)

    if annual_income[i] < 600000:
        score -= 40

    if missed_payments[i] >= 3:
        score -= 60

    if previous_default[i] == "Yes":
        score -= 90

    score = np.clip(score,300,900)

    credit_score.append(int(score))

credit_score = np.array(credit_score)

# -----------------------------
# Loan Amount
# -----------------------------

loan_amount = []

for income in annual_income:

    amount = np.random.uniform(
        0.15*income,
        2.2*income
    )

    amount = np.clip(amount,50000,3000000)

    loan_amount.append(int(amount))

loan_amount = np.array(loan_amount)

# -----------------------------
# Loan Term
# -----------------------------

loan_term = np.random.choice(
    [12,24,36,48,60,84,120,180,240],
    NUM_RECORDS,
    p=[0.06,0.10,0.18,0.20,0.22,0.10,0.07,0.04,0.03]
)

# -----------------------------
# Interest Rate
# -----------------------------

interest_rate = np.round(
    np.random.normal(10.5,2.3,NUM_RECORDS),
    2
)

interest_rate = np.clip(
    interest_rate,
    6.5,
    18
)

# -----------------------------
# DTI Ratio
# -----------------------------

dti_ratio = []

for income, loan in zip(annual_income, loan_amount):

    base = (loan / (income * 3.5)) * 100

    noise = np.random.normal(0, 6)

    ratio = base + noise

    ratio = max(10, min(ratio, 75))

    dti_ratio.append(round(ratio, 2))

dti_ratio = np.array(dti_ratio)

# ======================================================
# REALISTIC DEFAULT PROBABILITY
# ======================================================

risk = np.zeros(NUM_RECORDS)

risk += (750-credit_score)/120

risk += missed_payments*0.40

risk += (dti_ratio-30)/18

risk += (loan_amount/annual_income)*0.45

risk += (previous_default=="Yes")*1.6

risk += (annual_income<600000)*0.5

risk += np.random.normal(0,0.9,NUM_RECORDS)

# Shift probabilities so defaults are less common
probability = 1 / (1 + np.exp(-(risk - 1.8)))

loan_status = np.where(
    np.random.rand(NUM_RECORDS)<probability,
    "Yes",
    "No"
)

# -----------------------------
# DataFrame
# -----------------------------

df = pd.DataFrame({

    "Customer_ID":customer_id,
    "Age":age,
    "Occupation":occupation,
    "Annual_Income":annual_income,
    "Credit_Score":credit_score,
    "Existing_Loan":existing_loan,
    "Dependents":dependents,
    "Loan_Amount":loan_amount,
    "Loan_Term":loan_term,
    "Interest_Rate":interest_rate,
    "Missed_Payments":missed_payments,
    "Previous_Default":previous_default,
    "DTI_Ratio":dti_ratio,
    "Loan_Status":loan_status

})

df.to_csv(
    "data/loan_data.csv",
    index=False
)

print("Dataset generated successfully!")

print(df.head())

print("\nLoan Status Distribution")

print(df["Loan_Status"].value_counts())

print(f"\nTotal Records : {len(df)}")