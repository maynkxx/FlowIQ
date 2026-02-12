# Scalable End-to-End Data Pipeline

## Overview
This project implements a **production-style data pipeline** that ingests, processes, stores, and analyzes streaming sales data using Python and SQL.  
The pipeline follows real-world **data engineering practices** such as incremental processing, partitioned storage, and logging.

---

## Architecture
![FlowIQ Architecture](architecture.png)
Raw Data → Incremental Transform → Partitioned Parquet Storage → SQL Analytics → Automated Pipeline

---

## Features

- Simulated streaming data generation
- Data cleaning and transformation
- Incremental processing using checkpointing
- Partitioned Parquet storage (year/month/day)
- SQL analytics (revenue, top product, country insights)
- Centralized logging system
- Fully automated pipeline execution

---

## Tech Stack

- Python (Pandas)
- SQL (SQLite)
- Parquet (PyArrow)
- Logging
- Incremental Data Processing
- Partitioned Storage

---

## 📂 Project Structure

FlowIQ/
│
├── data/
│ ├── raw_sales.csv
│ ├── processed_sales.csv
│ ├── sales_partitioned/
│ └── .checkpoint
│
├── scripts/
│ ├── generate_data.py
│ ├── transform.py
│ ├── load.py
│ ├── query_data.py
│ └── logger.py
│
├── logs/
│ └── pipeline.log
│
├── pipeline.py
├── requirements.txt
└── README.md
