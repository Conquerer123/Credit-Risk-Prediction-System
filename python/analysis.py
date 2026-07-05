import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


def create_folders():
    os.makedirs("output/reports", exist_ok=True)
    os.makedirs("output/charts", exist_ok=True)


def save_report(df, filename):
    df.to_csv(f"output/reports/{filename}", index=False)


def main():

    create_folders()

    conn = sqlite3.connect("database/credit_risk.db")

    # ---------------- Portfolio Summary ----------------

    portfolio = pd.read_sql_query("""
        SELECT
            COUNT(*) AS Total_Customers,
            ROUND(AVG(Annual_Income), 2) AS Average_Income,
            ROUND(AVG(Credit_Score), 2) AS Average_Credit_Score,
            ROUND(AVG(Loan_Amount), 2) AS Average_Loan
        FROM loan_data
    """, conn)

    print("\n===== Portfolio Summary =====")
    print(portfolio)

    save_report(portfolio, "portfolio_summary.csv")

    # ---------------- Loan Status Distribution ----------------

    loan_status = pd.read_sql_query("""
        SELECT
            Loan_Status,
            COUNT(*) AS Customers
        FROM loan_data
        GROUP BY Loan_Status
    """, conn)

    print("\n===== Loan Status Distribution =====")
    print(loan_status)

    save_report(loan_status, "loan_status_distribution.csv")

    plt.figure(figsize=(6, 4))
    plt.bar(loan_status["Loan_Status"], loan_status["Customers"])
    plt.title("Loan Status Distribution")
    plt.xlabel("Loan Status")
    plt.ylabel("Customers")
    plt.tight_layout()
    plt.savefig("output/charts/loan_status_distribution.png")
    plt.close()

    # ---------------- Occupation Analysis ----------------

    occupation = pd.read_sql_query("""
        SELECT
            Occupation,
            COUNT(*) AS Customers,
            SUM(CASE WHEN Loan_Status='Yes' THEN 1 ELSE 0 END) AS Defaults
        FROM loan_data
        GROUP BY Occupation
    """, conn)

    print("\n===== Occupation Analysis =====")
    print(occupation)

    save_report(occupation, "occupation_analysis.csv")

    plt.figure(figsize=(6, 4))
    plt.bar(occupation["Occupation"], occupation["Defaults"])
    plt.title("Occupation-wise Defaults")
    plt.xlabel("Occupation")
    plt.ylabel("Defaults")
    plt.tight_layout()
    plt.savefig("output/charts/occupation_defaults.png")
    plt.close()

    # ---------------- Credit Score Segments ----------------

    credit = pd.read_sql_query("""
        SELECT
            CASE
                WHEN Credit_Score >= 750 THEN 'Excellent'
                WHEN Credit_Score >= 650 THEN 'Good'
                WHEN Credit_Score >= 550 THEN 'Average'
                ELSE 'Poor'
            END AS Segment,
            COUNT(*) AS Customers
        FROM loan_data
        GROUP BY Segment
    """, conn)

    print("\n===== Credit Score Segments =====")
    print(credit)

    save_report(credit, "credit_score_segments.csv")

    plt.figure(figsize=(6, 4))
    plt.bar(credit["Segment"], credit["Customers"])
    plt.title("Credit Score Segments")
    plt.xlabel("Segment")
    plt.ylabel("Customers")
    plt.tight_layout()
    plt.savefig("output/charts/credit_score_segments.png")
    plt.close()

    conn.close()

    print("\nReports and charts generated successfully!")


if __name__ == "__main__":
    main()