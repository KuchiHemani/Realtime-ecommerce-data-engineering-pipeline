# Real-Time E-Commerce Data Engineering Pipeline

An end-to-end local Data Engineering portfolio project built using Python, PySpark, SQL, and Parquet. The pipeline ingests e-commerce data, validates and transforms records, and generates analytics-ready datasets using a Bronze, Silver, and Gold architecture.

> **Project scope:** This project demonstrates local PySpark execution. AWS S3 and Glue files are configuration/integration placeholders. AWS deployment and Athena execution have not been performed.

## Architecture

```text
Orders, Customers, Products (CSV)
                 |
                 v
          Data Ingestion
                 |
                 v
          Bronze Layer
             Raw CSV
                 |
                 v
       PySpark Transformations
                 |
                 v
       Data Quality Validation
                 |
                 v
          Silver Layer
         Cleaned Parquet
                 |
                 v
           Gold Layer
           /        \
          v          v
    Daily Sales   Product Sales
```

## Technology Stack

- Python
- Apache PySpark
- SQL
- CSV and Parquet
- Pytest
- Git and GitHub
- AWS S3 / Glue integration placeholders

## Project Structure

```text
realtime-ecommerce-data-engineering-pipeline/
│
├── aws/
│   ├── glue_job.py
│   └── s3_config.py
├── data/
│   └── raw/
│       ├── customers.csv
│       ├── orders.csv
│       └── products.csv
├── screenshots/
│   ├── pipeline-success.png
│   ├── output-folders.png
│   └── pytest-results.png
├── sql/
│   ├── customer_analysis.sql
│   └── sales_analysis.sql
├── src/
│   ├── ingestion/
│   ├── transformations/
│   ├── validation/
│   └── pipeline.py
├── tests/
│   ├── conftest.py
│   └── test_pipeline.py
├── main.py
├── requirements.txt
└── README.md
```

## Pipeline Workflow

### 1. Data Ingestion
- Reads orders, customers, and products from CSV files.
- Ingests raw datasets into the Bronze layer.

### 2. Data Transformation
- Processes data using PySpark DataFrames.
- Joins orders with customer and product datasets.
- Cleans and transforms order records.
- Calculates revenue for completed orders.

### 3. Data Quality Validation
- Checks null order IDs.
- Identifies duplicate order IDs.
- Validates positive quantities.
- Validates non-negative prices.
- Checks valid order statuses and data references.

### 4. Data Storage

| Layer | Description |
|---|---|
| Bronze | Raw ingested CSV data |
| Silver | Cleaned and validated Parquet data |
| Gold | Daily sales and product sales aggregates |

## Execution Results

The pipeline was successfully executed locally.

| Metric | Result |
|---|---:|
| Source orders | 13 |
| Silver valid orders | 10 |
| Daily sales rows | 5 |
| Product sales rows | 4 |
| Data quality checks | All passed |
| Pipeline status | SUCCESS |

## Unit Testing

Executed using Pytest.

```text
tests/test_pipeline.py::test_completed_revenue_and_cancelled_zero PASSED
tests/test_pipeline.py::test_gold_product_aggregation PASSED

==================== 2 passed ====================
```

## Screenshots

### Pipeline Execution Success

![Pipeline execution](screenshots/pipeline-success.png)

### Bronze, Silver and Gold Output Structure

![Output folders](screenshots/output-folders.png)

### Automated Test Results

![Pytest results](screenshots/pytest-results.png)

## Setup and Execution

### Prerequisites

- Python
- Java
- PySpark-compatible environment

### Install Dependencies

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Run the Pipeline

```bash
python main.py
```

### Run Unit Tests

```bash
python -m pytest -v
```

Pipeline outputs are generated under the `output/` directory.

## Key Learning Outcomes

- Building an end-to-end data pipeline.
- Processing datasets with PySpark.
- Implementing data quality validation.
- Working with Bronze, Silver, and Gold architecture.
- Creating analytics-ready Parquet datasets.
- Writing automated pipeline tests.

## Future Enhancements

- Deploy the pipeline to AWS S3.
- Integrate AWS Glue for cloud ETL.
- Use Amazon Athena for querying cloud datasets.
- Add automated scheduling and monitoring.

## Author

**Hemani K**

Aspiring Data Engineer

Skills: Python | SQL | PySpark | AWS