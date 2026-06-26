import pandas as pd
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from database_connection.db_config import get_engine

def load_data():
    print("Loading data into PostgreSQL...")
    engine = get_engine()
    raw_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'raw'))
    
    files_to_tables = {
        'branches.csv': 'branches',
        'customers.csv': 'customers',
        'accounts.csv': 'accounts',
        'merchants.csv': 'merchants',
        'transactions.csv': 'transactions'
    }
    
    for file, table in files_to_tables.items():
        filepath = os.path.join(raw_dir, file)
        if os.path.exists(filepath):
            df = pd.read_csv(filepath)
            try:
                # Using if_exists='append' to respect DDL constraints already created
                df.to_sql(table, engine, if_exists='append', index=False)
                print(f"✅ Loaded {len(df)} rows into {table}")
            except Exception as e:
                print(f"❌ Failed to load {table}: {e}")
                
if __name__ == "__main__":
    load_data()
