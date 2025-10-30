# GCP Services Local Simulator

A free, offline simulator for learning Google Cloud Platform services without costs or cloud credentials.

## What This Project Does

This project provides a complete local simulation of Google Cloud Platform services, allowing you to:

- **Learn GCP concepts** without spending money on cloud resources
- **Practice and experiment** with BigQuery, BigTable, and Infrastructure services
- **Generate and analyze data** using SQLite databases instead of cloud databases
- **Simulate cloud infrastructure** including VMs, networks, and storage buckets
- **Work completely offline** with no internet connection required

Perfect for students, developers learning cloud technologies, and anyone who wants to understand GCP services before deploying to production.

## Two Versions Available

## Two Versions Available

### Version 1: Original GCP Version
Location: `Python-for-GCP-main/`

- Requires Google Cloud Platform account
- Has associated costs
- Needs credentials (key.json file)
- Requires internet connection

### Version 2: Local Version (Recommended for Learning)
Location: `Local_Version/`

- 100% Free - No costs
- No credentials needed
- Works offline - No internet needed

## Quick Start - Local Version

```bash
# 1. Install dependencies
pip install faker

# 2. Go to local version
cd Local_Version

# 3. Run interactive menu
menu.bat

# Or run individual scripts:
cd BigQuery_Local
python main.py
```

## Documentation

- Local version: Read `Local_Version/README.md`
- GCP version: See original documentation in `Python-for-GCP-main/`

## What the Local Version Includes

### BigQuery Local (SQLite)
- Database and table creation
- Fake data generation
- Data loading and extraction
- Analysis and statistics

### BigTable Local (Time Series)
- Sensor data simulation
- Time series storage
- Temperature and humidity tracking
- Real-time statistics

### Infrastructure Local (Simulation)
- VPC networks and subnets
- Virtual machine instances
- Storage buckets
- Disk management

## Project Structure

```
Python_for_GCP/
├── README.md                    # This file
│
├── Local_Version/               # Free version without GCP
│   ├── README.md               # Complete documentation
│   ├── QUICK_START.md          # Quick start guide
│   ├── menu.bat                # Interactive menu
│   ├── BigQuery_Local/         # BigQuery simulator
│   ├── BigTable_Local/         # BigTable simulator
│   └── Infrastructure_Local/   # Infrastructure simulator
│
└── Python-for-GCP-main/        # Original GCP version
    └── Python for GCP/
        ├── BigQuery with Python/
        ├── Cloud_BigTable/
        ├── compute_operations/
        └── Infra_with_python/
```

## Which Version Should You Use?

**For Learning:** Use the Local Version (`Local_Version/`)
- No costs involved
- Learn all concepts safely
- Practice without limits

**For Production:** Use the GCP Version (`Python-for-GCP-main/`)
- When you have budget
- When you need real cloud infrastructure
- When you're ready for deployment