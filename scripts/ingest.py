import pandas as pd

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_PATH = os.path.join(BASE_DIR, "data", "raw", "bank_transactions.csv")
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "raw", "standardized_transactions.csv")

def ingest_data():
    df = pd.read_csv(INPUT_PATH)

    print("Original Columns:", df.columns)

    # Rename columns
    df = df.rename(columns={
        "Account No": "account_no",
        "DATE": "date",
        "TRANSACTION DETAILS": "transaction_details",
        "CHQ.NO.": "cheque_no",
        "WITHDRAWAL AMT": "withdrawal_amt",
        "DEPOSIT AMT": "deposit_amt",
        "BALANCE AMT": "balance_amt"
    })

    # Select relevant columns
    df = df[
        [
            "account_no",
            "date",
            "transaction_details",
            "cheque_no",
            "withdrawal_amt",
            "deposit_amt",
            "balance_amt"
        ]
    ]

    # Save output
    df.to_csv(OUTPUT_PATH, index=False)

    print("Ingestion completed. Saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    ingest_data()