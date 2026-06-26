import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def main():
    print("🚀 Generating highly realistic banking sample data...")
    np.random.seed(42)
    
    # Target Metrics
    NUM_CUSTOMERS = 10000
    NUM_ACCOUNTS = 20000
    NUM_TRANSACTIONS = 100000
    NUM_FRAUD = 5000
    
    # 1. Branches
    branches_df = pd.DataFrame({
        'id': range(1, 51),
        'name': [f"Branch_{i}" for i in range(1, 51)],
        'city': np.random.choice(['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai'], 50),
        'state': ['State_X'] * 50,
        'zip_code': np.random.randint(100000, 999999, 50).astype(str)
    })
    
    # 2. Customers
    customers_df = pd.DataFrame({
        'id': range(1, NUM_CUSTOMERS + 1),
        'name': [f"Customer_{i}" for i in range(1, NUM_CUSTOMERS + 1)],
        'dob': pd.date_range(start='1960-01-01', end='2005-01-01', periods=NUM_CUSTOMERS).date,
        'email': [f"user{i}@example.com" for i in range(1, NUM_CUSTOMERS + 1)],
        'phone': [f'9{np.random.randint(100000000,999999999)}' for _ in range(NUM_CUSTOMERS)],
        'city': np.random.choice(['Mumbai', 'Delhi', 'Bangalore', 'Pune', 'Kolkata'], NUM_CUSTOMERS)
    })
    
    # 3. Accounts
    accounts_df = pd.DataFrame({
        'id': range(1, NUM_ACCOUNTS + 1),
        'customer_id': np.random.choice(customers_df['id'], NUM_ACCOUNTS),
        'branch_id': np.random.choice(branches_df['id'], NUM_ACCOUNTS),
        'account_type': np.random.choice(['SAVINGS', 'CURRENT', 'SALARY'], NUM_ACCOUNTS),
        'balance': np.random.uniform(1000, 1000000, NUM_ACCOUNTS).round(2),
        'status': np.random.choice(['ACTIVE', 'INACTIVE', 'SUSPENDED'], NUM_ACCOUNTS, p=[0.9, 0.08, 0.02])
    })
    
    # 4. Merchants
    NUM_MERCHANTS = 1000
    merchants_df = pd.DataFrame({
        'id': range(1, NUM_MERCHANTS + 1),
        'name': [f"Merchant_{i}" for i in range(1, NUM_MERCHANTS + 1)],
        'category': np.random.choice(['RETAIL', 'TRAVEL', 'ELECTRONICS', 'FOOD', 'GAMING'], NUM_MERCHANTS),
        'city': np.random.choice(['Mumbai', 'Delhi', 'Bangalore', 'International'], NUM_MERCHANTS),
        'risk_score': np.random.uniform(0, 100, NUM_MERCHANTS).round(2)
    })
    
    # 5. Transactions
    base_date = pd.Timestamp('2025-01-01')
    tx_dates = base_date + pd.to_timedelta(np.random.randint(0, 365*24*60*60, NUM_TRANSACTIONS), unit='s')
    
    transactions_df = pd.DataFrame({
        'id': range(1, NUM_TRANSACTIONS + 1),
        'account_id': np.random.choice(accounts_df['id'], NUM_TRANSACTIONS),
        'merchant_id': np.random.choice(merchants_df['id'], NUM_TRANSACTIONS),
        'amount': np.random.exponential(scale=3000, size=NUM_TRANSACTIONS).round(2), # Heavy tail distribution
        'type': np.random.choice(['CREDIT', 'DEBIT'], NUM_TRANSACTIONS, p=[0.2, 0.8]),
        'transaction_date': tx_dates,
        'status': np.random.choice(['COMPLETED', 'PENDING', 'FAILED'], NUM_TRANSACTIONS, p=[0.9, 0.05, 0.05]),
        'city': np.random.choice(['Mumbai', 'Delhi', 'Bangalore', 'International'], NUM_TRANSACTIONS),
        'location_lat': np.random.uniform(8.0, 37.0, NUM_TRANSACTIONS).round(4),
        'location_lon': np.random.uniform(68.0, 97.0, NUM_TRANSACTIONS).round(4)
    })
    
    # Inject Specific Fraud Events (5000 records)
    fraud_indices = np.random.choice(transactions_df.index, NUM_FRAUD, replace=False)
    
    # Rule 1 Fraud: High Amount
    idx_high_amount = fraud_indices[:2000]
    transactions_df.loc[idx_high_amount, 'amount'] = np.random.uniform(150000, 800000, 2000).round(2)
    
    # Rule 5 Fraud: Night Transactions
    idx_night = fraud_indices[2000:3500]
    # Set hour to 2 AM
    transactions_df.loc[idx_night, 'transaction_date'] = transactions_df.loc[idx_night, 'transaction_date'].apply(
        lambda x: x.replace(hour=np.random.randint(0, 4))
    )
    transactions_df.loc[idx_night, 'amount'] = np.random.uniform(50000, 100000, 1500).round(2)
    
    # Save to CSV
    raw_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'raw'))
    os.makedirs(raw_path, exist_ok=True)
    
    branches_df.to_csv(f'{raw_path}/branches.csv', index=False)
    customers_df.to_csv(f'{raw_path}/customers.csv', index=False)
    accounts_df.to_csv(f'{raw_path}/accounts.csv', index=False)
    merchants_df.to_csv(f'{raw_path}/merchants.csv', index=False)
    transactions_df.to_csv(f'{raw_path}/transactions.csv', index=False)
    
    print("✅ Successfully generated 10K customers, 20K accounts, 100K transactions!")

if __name__ == "__main__":
    main()
