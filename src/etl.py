"""
ETL (Extract, Transform, Load) module for processing orders data.
"""
import os
import pandas as pd
import sqlite3
from pathlib import Path


def create_raw_data_if_missing():
    """Create synthetic orders.csv if it doesn't exist."""
    raw_dir = Path("data/raw")
    raw_file = raw_dir / "orders.csv"
    
    if raw_file.exists():
        return
    
    # Create synthetic data with ~30 rows
    data = {
        'order_id': list(range(1001, 1031)),  # 30 orders
        'order_date': [
            '2025-01-01', '2025-01-02', '2025-01-03', '2025-01-04', '2025-01-05',
            '2025-01-06', '2025-01-07', '2025-01-08', '2025-01-09', '2025-01-10',
            '2025-01-11', '2025-01-12', '2025-01-13', '2025-01-14', '2025-01-15',
            '2025-01-16', '2025-01-17', '2025-01-18', '2025-01-19', '2025-01-20',
            '2025-01-21', '2025-01-22', '2025-01-23', '2025-01-24', '2025-01-25',
            '2025-01-26', '2025-01-27', '2025-01-28', '2025-01-29', '2025-01-30',
        ],
        'product': [
            'Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Laptop',
            'Mouse', 'Keyboard', 'Monitor', 'Laptop', 'Mouse',
            'Keyboard', 'Monitor', 'Laptop', 'Mouse', 'Keyboard',
            'Monitor', 'Laptop', 'Mouse', 'Keyboard', 'Monitor',
            'Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Laptop',
            'Mouse', 'Keyboard', 'Monitor', 'Laptop', 'Mouse',
        ],
        'quantity': [
            1, 5, 3, 1, '', 2, 4, 1, 1, '',
            2, 1, 3, '', 2, 1, 1, 5, 2, 1,
            2, '', 1, 1, 3, 2, '', 1, 1, 2,
        ],
        'unit_price': [
            999.99, 25.00, 79.99, 299.99, 999.99,
            25.00, 79.99, 299.99, 999.99, 25.00,
            79.99, 299.99, 999.99, 25.00, 79.99,
            299.99, 999.99, 25.00, 79.99, 299.99,
            999.99, 25.00, 79.99, 299.99, 999.99,
            25.00, 79.99, 299.99, 999.99, 25.00,
        ]
    }
    
    df = pd.DataFrame(data)
    raw_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(raw_file, index=False)
    print(f"Created synthetic data: {raw_file}")


def extract_transform_load():
    """ETL process: Extract, Transform, and Load."""
    # Create raw data if missing
    create_raw_data_if_missing()
    
    # Extract
    raw_file = Path("data/raw/orders.csv")
    df = pd.read_csv(raw_file)
    
    # Transform
    df['quantity'] = df['quantity'].fillna(1)
    df['quantity'] = df['quantity'].astype(int)
    df['unit_price'] = df['unit_price'].astype(float)
    df['revenue'] = df['quantity'] * df['unit_price']
    
    # Load to CSV
    processed_dir = Path("data/processed")
    processed_dir.mkdir(parents=True, exist_ok=True)
    processed_file = processed_dir / "orders_clean.csv"
    df.to_csv(processed_file, index=False)
    print(f"Saved cleaned data to: {processed_file}")
    
    # Load to SQLite
    db_dir = Path("db")
    db_dir.mkdir(parents=True, exist_ok=True)
    db_file = db_dir / "orders.db"
    
    conn = sqlite3.connect(db_file)
    df.to_sql('orders_clean', conn, if_exists='replace', index=False)
    conn.close()
    print(f"Saved to database: {db_file}")
    
    return df


def print_kpis(df):
    """Print KPIs to console."""
    total_orders = len(df)
    total_revenue = df['revenue'].sum()
    top_product = df.groupby('product')['revenue'].sum().idxmax()
    top_product_revenue = df.groupby('product')['revenue'].sum().max()
    
    print("\n" + "="*50)
    print("ETL KPIs")
    print("="*50)
    print(f"Total Orders: {total_orders}")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Top Product by Revenue: {top_product} (${top_product_revenue:,.2f})")
    print("="*50 + "\n")


if __name__ == "__main__":
    df = extract_transform_load()
    print_kpis(df)
