# Quick Start Guide

## Step 1: Install Python

Download Python 3.7+ from python.org

## Step 2: Install Dependencies

```bash
pip install faker
```

## Step 3: Run the Project

### Option A: Use the Menu
```bash
menu.bat
```

### Option B: Run Modules Individually

BigQuery Local:
```bash
cd BigQuery_Local
python main.py
```

BigTable Local:
```bash
cd BigTable_Local
python load_ts_data.py
```

Infrastructure Local:
```bash
cd Infrastructure_Local
python main.py
```

## What You'll See

### BigQuery Output
- Creates database with 500 fake user records
- Shows statistics (countries, cities)
- Exports data to CSV

### BigTable Output
- Creates 100 time series records
- Temperature and humidity data
- Shows averages and ranges

### Infrastructure Output
- Creates 12 VM instances
- 4 networks and subnets
- 16 storage buckets
- Saves everything to JSON file

## Verify It Worked

Check these files were created:
- BigQuery_Local/local_database.db
- BigTable_Local/bigtable_local.db
- Infrastructure_Local/infrastructure_state.json
- data/source/*.csv
- data/destination/extracted_data.csv

## Troubleshooting

**Error: No module named 'faker'**
Solution: Run pip install faker

**Error: Permission denied**
Solution: Run terminal as administrator

**Error: Python not found**
Solution: Add Python to PATH or use full path

## Next Steps

- Open .db files with DB Browser for SQLite
- Check CSV files in data/ folders
- Read TESTING_GUIDE.md for more details
- Modify code and experiment
