import sqlite3
from var import *

def create_bt_instance():
    """
    Simulates creating a BigTable instance locally
    """
    print(f"[OK] Simulated BigTable instance: {instance_name}")
    print(f"   (On GCP this would be: bigtable.Client(project='project-id').instance('{instance_name}'))")
    return True

def create_bt_table():
    """
    Creates a SQLite table that simulates BigTable for time series
    """
    conn = sqlite3.connect(bigtable_db)
    cursor = conn.cursor()
    
    # Table for time series data with columns for temperature and humidity
    cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS {table_name} (
            row_key TEXT PRIMARY KEY,
            timestamp TIMESTAMP,
            temperature REAL,
            humidity REAL
        )
    ''')
    
    conn.commit()
    conn.close()
    
    print(f"[OK] Simulated BigTable table: {table_name}")
    print(f"   Columns: row_key, timestamp, temperature, humidity")

if __name__ == "__main__":
    print("Creating BigTable instance and table (local)...")
    create_bt_instance()
    create_bt_table()
    print("\n[OK] Instance and table created successfully")
