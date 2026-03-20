import pandas as pd

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_PATH = os.path.join(BASE_DIR, "data", "raw", "standardized_transactions.csv")
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "processed", "clean_transactions.csv")
def classify_transaction(details):
    details = str(details).lower()

    if "atm" in details:
        return "ATM"
    elif "upi" in details:
        return "UPI"
    elif "amazon" in details or "flipkart" in details:
        return "Shopping"
    elif "swiggy" in details or "zomato" in details:
        return "Food"
    elif "salary" in details:
        return "Salary"
    else:
        return "Other"


def transform_data():
    df = pd.read_csv(INPUT_PATH)

    # Handle missing values
    df["withdrawal_amt"] = df["withdrawal_amt"].fillna(0)
    df["deposit_amt"] = df["deposit_amt"].fillna(0)

    # Create transaction_type
    df["transaction_type"] = df.apply(
        lambda row: "debit" if row["withdrawal_amt"] > 0 else "credit",
        axis=1
    )

    # Create unified amount column
    df["amount"] = df.apply(
        lambda row: row["withdrawal_amt"] if row["withdrawal_amt"] > 0 else row["deposit_amt"],
        axis=1
    )

    # Convert date
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Drop invalid dates
    df = df.dropna(subset=["date"])

    # Categorize transactions
    df["category"] = df["transaction_details"].apply(classify_transaction)

    # Remove unnecessary columns
    df = df.drop(columns=["withdrawal_amt", "deposit_amt"])

    # Save cleaned data
    df.to_csv(OUTPUT_PATH, index=False)

    print("Transformation completed. Saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    transform_data()