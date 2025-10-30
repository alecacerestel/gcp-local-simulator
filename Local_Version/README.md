# Local Version - Python for GCP

A free local version that simulates GCP services without costs or cloud credentials.

## What's Included

### BigQuery Local (SQLite)
- Database and table creation
- Fake data generation with Faker
- Data loading from CSV
- Data extraction and analysis

### BigTable Local (Time Series)
- Time series data storage
- Temperature and humidity tracking
- Real-time statistics

### Infrastructure Local (Simulation)
- VPC networks and subnets
- VM instances (saved in JSON)
- Storage buckets (local folders)
- Disk management

## Installation

Requirements: Python 3.7 or higher

Install dependencies:
```
pip install faker
```

## Quick Start

### Method 1: Interactive Menu
```
menu.bat
```

### Method 2: Run Individual Modules

BigQuery:
```
cd BigQuery_Local
python main.py
```

BigTable:
```
cd BigTable_Local
python load_ts_data.py
```

Infrastructure:
```
cd Infrastructure_Local
python main.py
```

### Method 3: Run All at Once
```
powershell -ExecutionPolicy Bypass -File EJECUTAR_TODO.ps1
```

## What Gets Created

### BigQuery Local
- Database: local_database.db
- CSV files in: data/source/
- Extracted data in: data/destination/

### BigTable Local
- Database: bigtable_local.db
- 100 time series records
- Temperature and humidity statistics

### Infrastructure Local
- JSON file: infrastructure_state.json
- Local buckets in: ../data/buckets/
- Simulated VMs, networks, and disks

## Project Structure

```
Local_Version/
 BigQuery_Local/
    main.py
    create_bq.py
    generate_data.py
    load_bq.py
    extract_bq.py
    var.py
 BigTable_Local/
    load_ts_data.py
    create_bt.py
    var.py
 Infrastructure_Local/
    main.py
    network.py
    compute.py
    storage.py
 menu.bat
 EJECUTAR_TODO.ps1
 requirements.txt
```

## Documentation

- QUICK_START.md - Getting started guide
- TESTING_GUIDE.md - How to test and verify
- COMPARISON.md - Comparison with real GCP

## Clean Up Generated Files

Remove all generated data:
```
menu.bat
```
Choose option 5 (Clean everything)

## Why Use This?

- Learn GCP concepts without costs
- No cloud account needed
- Works offline
- Perfect for students and practice
