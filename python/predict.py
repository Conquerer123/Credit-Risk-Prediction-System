from predictor import predict_credit_risk

# --------------------------------------------------
# Sample Customers
# --------------------------------------------------

CUSTOMERS = {

    "Low Risk": {
        "Age": 30,
        "Occupation": "Salaried",
        "Annual_Income": 1800000,
        "Credit_Score": 790,
        "Existing_Loan": "No",
        "Dependents": 1,
        "Loan_Amount": 500000,
        "Loan_Term": 36,
        "Interest_Rate": 8.2,
        "Missed_Payments": 0,
        "Previous_Default": "No",
        "DTI_Ratio": 18
    },

    "Medium Risk": {
        "Age": 37,
        "Occupation": "Self-Employed",
        "Annual_Income": 1100000,
        "Credit_Score": 640,
        "Existing_Loan": "Yes",
        "Dependents": 2,
        "Loan_Amount": 1200000,
        "Loan_Term": 60,
        "Interest_Rate": 10.5,
        "Missed_Payments": 2,
        "Previous_Default": "No",
        "DTI_Ratio": 36
    },

    "High Risk": {
        "Age": 26,
        "Occupation": "Business",
        "Annual_Income": 450000,
        "Credit_Score": 470,
        "Existing_Loan": "Yes",
        "Dependents": 4,
        "Loan_Amount": 1800000,
        "Loan_Term": 84,
        "Interest_Rate": 15.2,
        "Missed_Payments": 7,
        "Previous_Default": "Yes",
        "DTI_Ratio": 72
    }

}

customer = CUSTOMERS["Medium Risk"]

result = predict_credit_risk(customer)

print("\n")
print("=" * 65)
print("               CREDIT RISK ANALYSIS REPORT")
print("=" * 65)

print("\nCUSTOMER PROFILE")
print("-" * 65)

for key, value in customer.items():

    if "Income" in key or "Amount" in key:
        print(f"{key:<20}: ₹{value:,.0f}")
    else:
        print(f"{key:<20}: {value}")

print("\nMODEL PREDICTION")
print("-" * 65)

print(f"Probability of Default : {result['probability']:.2f}%")
print(f"Risk Category          : {result['risk']}")
print(f"Recommendation         : {result['recommendation']}")

print("=" * 65)