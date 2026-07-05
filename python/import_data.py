import sqlite3
import pandas as pd

# Read CSV
df = pd.read_csv("data/loan_data.csv")

# Connect/Create SQLite database
conn = sqlite3.connect("database/credit_risk.db")

# Store data
df.to_sql("loan_data", conn, if_exists="replace", index=False)

conn.commit()
conn.close()

print("Data imported successfully into SQLite!")