import pandas as pd
import sqlite3

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_PATH = os.path.join(BASE_DIR, "data", "processed", "clean_transactions.csv")
DB_PATH = os.path.join(BASE_DIR, "db", "transactions.db")
conn = sqlite3.connect(DB_PATH)


def load_data():
    # Read cleaned data
    df = pd.read_csv(INPUT_PATH)

    # Connect to SQLite
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        account_no TEXT,
        date TEXT,
        transaction_details TEXT,
        cheque_no TEXT,
        balance_amt REAL,
        transaction_type TEXT,
        amount REAL,
        category TEXT
    )
    """)

    # Load data
    df.to_sql("transactions", conn, if_exists="replace", index=False)

    conn.commit()
    conn.close()

    print("Data loaded into database successfully!")


if __name__ == "__main__":
    load_data()