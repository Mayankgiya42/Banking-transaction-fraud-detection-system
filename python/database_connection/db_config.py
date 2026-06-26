import os
import psycopg2
from sqlalchemy import create_engine

# Database config fallback for local dev
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'banking_db')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASS = os.getenv('DB_PASS', 'YOUR_PASSWORD')

def get_connection():
    """Get Raw Psycopg2 Connection"""
    try:
        conn = psycopg2.connect(
            host=DB_HOST, port=DB_PORT, 
            dbname=DB_NAME, user=DB_USER, password=DB_PASS
        )
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None

def get_engine():
    """Get SQLAlchemy Engine"""
    conn_str = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    return create_engine(conn_str)
