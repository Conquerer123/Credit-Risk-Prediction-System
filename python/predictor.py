import joblib
import pandas as pd

# ---------------------------------------
# Load Model
# ---------------------------------------

model = joblib.load("models/credit_risk_model.pkl")
encoders = joblib.load("models/label_encoders.pkl")
scaler = joblib.load("models/scaler.pkl")


def predict_credit_risk(customer):

    df = pd.DataFrame([customer])

    # Encode categorical columns
    for col in ["Occupation", "Existing_Loan", "Previous_Default"]:
        df[col] = encoders[col].transform(df[col])

    # Scale features
    df_scaled = scaler.transform(df)

    # Prediction
    prediction = model.predict(df_scaled)[0]
    probability = model.predict_proba(df_scaled)[0][1] * 100

    # Risk Category
    if probability < 30:
        risk = "LOW"
        recommendation = "Loan can be approved."

    elif probability < 70:
        risk = "MEDIUM"
        recommendation = "Further financial verification recommended."

    else:
        risk = "HIGH"
        recommendation = "Loan should undergo manual credit review."

    return {
        "prediction": prediction,
        "probability": probability,
        "risk": risk,
        "recommendation": recommendation
    }