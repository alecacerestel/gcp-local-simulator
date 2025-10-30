import sqlite3
import csv
import os
from var import *

def extract_bq():
    """
    Extracts data from the SQLite database and exports it to CSV
    (Replaces extraction from BigQuery to Cloud Storage)
    """
    # Create destination directory if it doesn't exist
    os.makedirs(destination_folder, exist_ok=True)
    
    conn = sqlite3.connect(database_name)
    cursor = conn.cursor()
    
    # Query all data
    cursor.execute(f"SELECT * FROM {my_table}")
    rows = cursor.fetchall()
    
    # Get column names
    column_names = [description[0] for description in cursor.description]
    
    # Export to CSV
    output_file = os.path.join(destination_folder, "extracted_data.csv")
    
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(column_names)
        writer.writerows(rows)
    
    conn.close()
    
    print(f"[OK] {len(rows)} rows extracted")
    print(f"File saved: {output_file}")
    
    # Show some statistics
    print("\nStatistics:")
    conn = sqlite3.connect(database_name)
    cursor = conn.cursor()
    
    cursor.execute(f"SELECT COUNT(*) FROM {my_table}")
    total = cursor.fetchone()[0]
    print(f"   Total records: {total}")
    
    cursor.execute(f"SELECT COUNT(DISTINCT country) FROM {my_table}")
    countries = cursor.fetchone()[0]
    print(f"   Unique countries: {countries}")
    
    cursor.execute(f"SELECT COUNT(DISTINCT city) FROM {my_table}")
    cities = cursor.fetchone()[0]
    print(f"   Unique cities: {cities}")
    
    conn.close()
