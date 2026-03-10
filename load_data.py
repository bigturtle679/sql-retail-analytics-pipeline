import pandas as pd
import sqlite3

df = pd.read_csv("data/sales.csv", encoding="latin1")

# standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# remove duplicate rows
df = df.drop_duplicates()

# convert numeric columns safely
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")

# remove rows where sales is missing
df = df.dropna(subset=["sales"])

conn = sqlite3.connect("sales.db")

df.to_sql("sales", conn, if_exists="replace", index=False)

print("Dataset cleaned and loaded into SQLite successfully.")

conn.close()