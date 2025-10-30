from faker import Faker
import csv
import datetime
import os
from var import *

def generate_data(num_rows):
    """
    Generates fake data using Faker and saves it to a local CSV file
    (Replaces the GCP version that uploaded to Cloud Storage)
    """
    fake = Faker()
    now = datetime.datetime.now()
    filename = "data_" + now.strftime("%Y%m%d%H%M%S") + ".csv"
    
    # Create directory if it doesn't exist
    os.makedirs(src_folder, exist_ok=True)
    
    filepath = os.path.join(src_folder, filename)
    
    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['id', 'name', 'email', 'description', 'address', 'city', 'state',
                      'country', 'birthdate', 'password', 'last_login']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for i in range(num_rows):
            writer.writerow(
                {
                    'id': fake.random_int(),
                    'name': fake.name(),
                    'email': fake.email(),
                    'description': fake.sentence(),
                    'address': fake.street_address(),
                    'city': fake.city(),
                    'state': fake.state(),
                    'country': fake.country(),
                    'birthdate': fake.date(),
                    'password': fake.password(),
                    'last_login': fake.date_time()
                }
            )
    
    print(f"[OK] Data generated: {num_rows} records")
    print(f"File saved: {filepath}")
    
    return filename
