import pandas as pd
import sqlite3

def load_and_clean(input_path="data/raw/Telco_customer_churn.csv"):
    df = pd.read_csv(input_path)

    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df['TotalCharges'] = df['TotalCharges'].fillna(0)

    df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})

    return df

def save_outputs(df, csv_path="data/processed/telco_cleaned.csv", db_path="database/telco.db"):
    df.to_csv(csv_path, index=False)
    conn = sqlite3.connect(db_path)
    df.to_sql("customers", conn, if_exists="replace", index=False)
    conn.close()

if __name__ == "__main__":
    df = load_and_clean()
    save_outputs(df)
    print(f"Cleaned {df.shape[0]} rows, {df.shape[1]} columns.")
    print(df.isnull().sum().sum(), "nulls remaining.")