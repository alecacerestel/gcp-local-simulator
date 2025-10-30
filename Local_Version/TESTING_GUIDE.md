# Testing Guide

## Test BigQuery Local

Run:
```bash
cd BigQuery_Local
python main.py
```

Expected output:
- [OK] Database created
- [OK] Data generated: 500 records
- [OK] 500 rows loaded
- [OK] Rows extracted
- Statistics displayed

Verify:
```bash
# Check database exists
dir local_database.db

# Check CSV files
dir ..\data\source\
dir ..\data\destination\
```

## Test BigTable Local

Run:
```bash
cd BigTable_Local
python load_ts_data.py
```

Expected output:
- [OK] BigTable instance created
- [OK] Table created
- Loading 100 time series records
- [OK] 100 records loaded
- Temperature and humidity statistics

Verify:
```bash
dir bigtable_local.db
```

## Test Infrastructure Local

Run:
```bash
cd Infrastructure_Local
python main.py
```

Expected output:
- Step 1: Creating network infrastructure
- Step 2: Creating Compute Engine instances
- Step 3: Creating multiple VMs
- Step 4: Creating storage buckets
- Step 5: Creating and attaching disks
- Infrastructure summary displayed

Verify:
```bash
dir infrastructure_state.json
dir ..\data\buckets\
```

## View Data

### SQLite Databases
Download DB Browser for SQLite: https://sqlitebrowser.org

Open files:
- BigQuery_Local/local_database.db
- BigTable_Local/bigtable_local.db

### CSV Files
Open with Excel or text editor:
- data/source/data_*.csv
- data/destination/extracted_data.csv

### JSON Files
Open with text editor:
- Infrastructure_Local/infrastructure_state.json

## Common Issues

**Issue: Module not found**
Solution: pip install faker

**Issue: File not found**
Solution: Run from correct directory

**Issue: Permission error**
Solution: Run as administrator

**Issue: Database locked**
Solution: Close DB Browser before running scripts

## Clean Up

Remove all generated files:
```bash
menu.bat
# Choose option 5
```

Or manually:
```bash
del /Q *.db
del /Q BigQuery_Local\*.db
del /Q BigTable_Local\*.db
del /Q Infrastructure_Local\*.json
rmdir /S /Q data
```
