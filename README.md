# Real-Time E-Commerce Data Engineering Pipeline

Local portfolio project demonstrating a Bronze → Silver → Gold pipeline with Python, PySpark, CSV, Parquet, data-quality checks, and SQL analytics.

**Important scope note:** this ZIP contains a local Spark implementation. It does not create AWS resources or claim S3, Glue, or Athena execution. The `aws/` files are integration placeholders for a later cloud phase.

## Architecture
CSV source data → Bronze raw CSV → PySpark validation/transformation → Silver Parquet → Gold daily/product aggregates.

## Setup (Windows PowerShell)
Requirements: Python 3.10–3.13 recommended and Java 17.

```powershell
python --version
java -version
python -m venv venv
.\venv\Scripts\Activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
pytest -q
```

Outputs are written under `output/bronze`, `output/silver`, and `output/gold`.

## Quality rules
Required IDs, deduplication by order ID, positive quantity, non-negative price, valid order status, valid date, and known customer/product references. Revenue is recognized only for COMPLETED orders.

Sample CSV records are synthetic. Capture screenshots only after running the project successfully. Create a public GitHub repository named `realtime-ecommerce-data-engineering-pipeline` and upload the extracted folder contents.
