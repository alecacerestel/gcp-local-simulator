import sqlite3
import csv
import os
from var import *

def load_bq(filename):
    """
    Loads data from a CSV file to the local SQLite database
    (Replaces loading to BigQuery)
    """
    filepath = os.path.join(src_folder, filename)
    
    if not os.path.exists(filepath):
        print(f"[ERROR] File {filepath} does not exist")
        return
    
    conn = sqlite3.connect(database_name)
    cursor = conn.cursor()
    
    # Read the CSV and load the data
    with open(filepath, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        rows_loaded = 0
        
        for row in reader:
            cursor.execute(f'''
                INSERT INTO {my_table} 
                (id, name, email, description, address, city, state, country, birthdate, password, last_login)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                row['id'], row['name'], row['email'], row['description'],
                row['address'], row['city'], row['state'], row['country'],
                row['birthdate'], row['password'], row['last_login']
            ))
            rows_loaded += 1
    
    conn.commit()
    conn.close()
    
    print(f"[OK] {rows_loaded} rows loaded into {my_table}")
