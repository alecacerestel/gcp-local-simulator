import sqlite3
from var import *

def create_bq():
    """
    Creates a local SQLite database and a table
    (Replaces GCP BigQuery)
    """
    conn = sqlite3.connect(database_name)
    cursor = conn.cursor()
    
    # Create table with equivalent schema
    cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS {my_table} (
            id INTEGER,
            name TEXT,
            email TEXT,
            description TEXT,
            address TEXT,
            city TEXT,
            state TEXT,
            country TEXT,
            birthdate DATE,
            password TEXT,
            last_login TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    
    print(f"[OK] Database created: {database_name}")
    print(f"[OK] Table created: {my_table}")
