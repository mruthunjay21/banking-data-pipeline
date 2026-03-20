import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "db", "transactions.db")
OUTPUT_DIR = os.path.join(BASE_DIR, "reports")
conn = sqlite3.connect(DB_PATH)

os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM transactions", conn)
    conn.close()

    # Convert types
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    # Drop invalid rows
    df = df.dropna(subset=["date", "amount"])

    return df


# -----------------------------
# 1. Transactions Over Time
# -----------------------------
def transactions_over_time(df):
    trend = df.groupby(df["date"].dt.date)["amount"].sum()

    plt.figure()
    trend.plot()

    plt.title("Transaction Amount Over Time")
    plt.xlabel("Date")
    plt.ylabel("Total Amount")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(os.path.join(OUTPUT_DIR, "transactions_over_time.png"))
    plt.close()


# -----------------------------
# 2. Debit vs Credit
# -----------------------------
def debit_vs_credit(df):
    summary = df.groupby("transaction_type")["amount"].sum()

    plt.figure()
    ax = summary.plot(kind="bar")

    total = summary.sum()

    # Add percentage labels
    for i, val in enumerate(summary):
        percent = (val / total) * 100
        ax.text(i, val, f"{percent:.1f}%", ha='center', va='bottom')

    plt.title("Debit vs Credit Distribution (%)")
    plt.xlabel("Transaction Type")
    plt.ylabel("Total Amount")

    plt.tight_layout()

    plt.savefig(os.path.join(OUTPUT_DIR, "debit_vs_credit.png"))
    plt.close()


# -----------------------------
# 3. Spending by Category
# -----------------------------
def category_spending(df):
    category = df.groupby("category")["amount"].sum().sort_values(ascending=False)

    # Take top 8 categories (cleaner visualization)
    category = category.head(8)

    plt.figure()
    category.plot(kind="bar")

    plt.title("Top Spending Categories")
    plt.xlabel("Category")
    plt.ylabel("Total Amount")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(os.path.join(OUTPUT_DIR, "category_spending.png"))
    plt.close()


# -----------------------------
# 4. Monthly Trend
# -----------------------------
def monthly_trend(df):
    monthly = df.groupby(df["date"].dt.to_period("M"))["amount"].sum()

    plt.figure()
    monthly.plot()

    plt.title("Monthly Transaction Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Amount")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(os.path.join(OUTPUT_DIR, "monthly_trend.png"))
    plt.close()


# -----------------------------
# Main Runner
# -----------------------------
def main():
    print("Loading data...")
    df = load_data()

    print("Generating reports...")

    transactions_over_time(df)
    debit_vs_credit(df)
    category_spending(df)
    monthly_trend(df)

    print(f"All reports generated successfully in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()