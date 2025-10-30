import sqlite3
from datetime import datetime, timedelta
import random
from var import *
from create_bt import create_bt_instance, create_bt_table

def load_ts_data(num_records=100):
    """
    Loads time series data (temperature and humidity) simulating BigTable
    """
    # Ensure the table exists
    create_bt_instance()
    create_bt_table()
    
    conn = sqlite3.connect(bigtable_db)
    cursor = conn.cursor()
    
    start_time = datetime(2022, 1, 1)
    
    print(f"\nLoading {num_records} time series records...")
    
    for i in range(num_records):
        timestamp = start_time + timedelta(minutes=i*10)
        row_key = f'row-{timestamp.isoformat()}'
        
        temperature = round(random.uniform(20, 30), 2)
        humidity = round(random.uniform(30, 70), 2)
        
        cursor.execute(f'''
            INSERT OR REPLACE INTO {table_name} 
            (row_key, timestamp, temperature, humidity)
            VALUES (?, ?, ?, ?)
        ''', (row_key, timestamp, temperature, humidity))
        
        if (i + 1) % 20 == 0:
            print(f"   Loaded: {i + 1}/{num_records} records")
    
    conn.commit()
    conn.close()
    
    print(f"[OK] {num_records} records loaded successfully")
    
    # Show statistics
    show_statistics()

def show_statistics():
    """
    Shows statistics of time series data
    """
    conn = sqlite3.connect(bigtable_db)
    cursor = conn.cursor()
    
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    total = cursor.fetchone()[0]
    
    cursor.execute(f"SELECT AVG(temperature), MIN(temperature), MAX(temperature) FROM {table_name}")
    temp_stats = cursor.fetchone()
    
    cursor.execute(f"SELECT AVG(humidity), MIN(humidity), MAX(humidity) FROM {table_name}")
    hum_stats = cursor.fetchone()
    
    print("\nData statistics:")
    print(f"   Total records: {total}")
    print(f"   Temperature - Average: {temp_stats[0]:.2f}C, Min: {temp_stats[1]:.2f}C, Max: {temp_stats[2]:.2f}C")
    print(f"   Humidity - Average: {hum_stats[0]:.2f}%, Min: {hum_stats[1]:.2f}%, Max: {hum_stats[2]:.2f}%")
    
    conn.close()

if __name__ == "__main__":
    print("=" * 60)
    print("LOCAL BIGTABLE SIMULATOR - Time Series")
    print("=" * 60)
    load_ts_data(100)
    print("\n[OK] Process completed")
