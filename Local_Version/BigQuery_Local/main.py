from var import *
from load_bq import *
from generate_data import *
from create_bq import *
from extract_bq import *

print("=" * 60)
print("LOCAL BIGQUERY SIMULATOR (No GCP)")
print("=" * 60)
print()

# NO key.json file or GCP credentials needed
# Everything works locally with SQLite

print("Step 1: Creating database and table...")
create_bq()
print()

print("Step 2: Generating fake data...")
filename = generate_data(500)  # You can change the number of records
print()

print("Step 3: Loading data into database...")
load_bq(filename)
print()

print("Step 4: Extracting data and generating report...")
extract_bq()
print()

print("=" * 60)
print("PROCESS COMPLETED")
print(f"Database: {database_name}")
print(f"Source data: {src_folder}")
print(f"Extracted data: {destination_folder}")
print("=" * 60)
