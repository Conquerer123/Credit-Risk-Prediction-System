import sqlite3
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler


def load_and_preprocess():

    # -----------------------------
    # Load data from SQLite
    # -----------------------------

    conn = sqlite3.connect("database/credit_risk.db")

    df = pd.read_sql_query("SELECT * FROM loan_data", conn)

    conn.close()

    # -----------------------------
    # Encode categorical columns
    # -----------------------------

    categorical_columns = [
        "Occupation",
        "Existing_Loan",
        "Previous_Default",
        "Loan_Status"
    ]

    encoders = {}

    for col in categorical_columns:

        encoder = LabelEncoder()

        df[col] = encoder.fit_transform(df[col])

        encoders[col] = encoder

    # -----------------------------
    # Features and Target
    # -----------------------------

    X = df.drop(columns=["Customer_ID", "Loan_Status"])

    y = df["Loan_Status"]

    feature_names = X.columns.tolist()

    # -----------------------------
    # Feature Scaling
    # -----------------------------

    scaler = StandardScaler()

    X = scaler.fit_transform(X)

    # -----------------------------
    # Train-Test Split
    # -----------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    return (
        X_train,
        X_test,
        y_train,
        y_test,
        scaler,
        encoders,
        feature_names
    )