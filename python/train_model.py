from preprocess import load_and_preprocess

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    ConfusionMatrixDisplay,
)

import matplotlib.pyplot as plt
import pandas as pd
import joblib
import os


def evaluate_model(model, X_test, y_test, model_name):

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions)
    recall = recall_score(y_test, predictions)
    f1 = f1_score(y_test, predictions)
    roc_auc = roc_auc_score(y_test, probabilities)

    print("\n" + "=" * 50)
    print(model_name)
    print("=" * 50)

    print(f"Accuracy : {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall   : {recall:.4f}")
    print(f"F1 Score : {f1:.4f}")
    print(f"ROC AUC  : {roc_auc:.4f}")

    return accuracy, f1


def save_confusion_matrix(model, X_test, y_test):

    os.makedirs("output/charts", exist_ok=True)

    ConfusionMatrixDisplay.from_estimator(
        model,
        X_test,
        y_test
    )

    plt.title("Confusion Matrix")
    plt.tight_layout()
    plt.savefig("output/charts/confusion_matrix.png")
    plt.close()


def save_feature_importance(model, feature_names):

    importance = pd.DataFrame({
        "Feature": feature_names,
        "Importance": model.feature_importances_
    })

    importance = importance.sort_values(
        by="Importance",
        ascending=False
    )

    plt.figure(figsize=(10,5))

    plt.bar(
        importance["Feature"],
        importance["Importance"]
    )

    plt.xticks(rotation=45, ha="right")

    plt.title("Feature Importance")

    plt.tight_layout()

    plt.savefig(
        "output/charts/feature_importance.png"
    )

    plt.close()


def main():

    (
        X_train,
        X_test,
        y_train,
        y_test,
        scaler,
        encoders,
        feature_names,
    ) = load_and_preprocess()

    logistic = LogisticRegression(
        max_iter=3000,
        random_state=42
    )

    forest = RandomForestClassifier(
        n_estimators=300,
        max_depth=10,
        min_samples_leaf=5,
        random_state=42
    )

    logistic.fit(X_train, y_train)

    forest.fit(X_train, y_train)

    logistic_accuracy, logistic_f1 = evaluate_model(
        logistic,
        X_test,
        y_test,
        "Logistic Regression"
    )

    forest_accuracy, forest_f1 = evaluate_model(
        forest,
        X_test,
        y_test,
        "Random Forest"
    )

    if forest_f1 >= logistic_f1:
        best_model = forest
        best_name = "Random Forest"
    else:
        best_model = logistic
        best_name = "Logistic Regression"

    os.makedirs("models", exist_ok=True)

    joblib.dump(best_model, "models/credit_risk_model.pkl")
    joblib.dump(encoders, "models/label_encoders.pkl")
    joblib.dump(scaler, "models/scaler.pkl")

    save_confusion_matrix(best_model, X_test, y_test)

    if best_name == "Random Forest":
        save_feature_importance(best_model, feature_names)

    print("\n" + "=" * 50)
    print(f"Best Model : {best_name}")
    print("Model saved successfully!")
    print("Confusion Matrix saved!")
    print("Feature Importance saved!")
    print("=" * 50)


if __name__ == "__main__":
    main()