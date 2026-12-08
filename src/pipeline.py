
from pathlib import Path
from pyspark.sql import SparkSession

from src.ingestion.extract import read_source_data, write_bronze
from src.transformations.transform import build_silver_orders, build_gold_tables
from src.validation.quality_checks import validate_orders

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw"
OUTPUT = ROOT / "output"


def run_pipeline():
    spark = (
        SparkSession.builder
        .appName("ECommercePipeline")
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "2")
        .config(
            "spark.hadoop.fs.file.impl",
            "org.apache.hadoop.fs.RawLocalFileSystem"
        )
        .config("spark.hadoop.fs.permissions.umask-mode", "000")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    try:
        orders, customers, products = read_source_data(spark, DATA)

        write_bronze(
            orders, customers, products, OUTPUT / "bronze"
        )

        silver = build_silver_orders(orders, customers, products)
        checks = validate_orders(silver)

        silver.write.mode("overwrite").parquet(
            str(OUTPUT / "silver" / "orders")
        )

        daily, products_gold = build_gold_tables(silver)

        daily.write.mode("overwrite").parquet(
            str(OUTPUT / "gold" / "daily_sales")
        )

        products_gold.write.mode("overwrite").parquet(
            str(OUTPUT / "gold" / "product_sales")
        )

        print("\n========== E-COMMERCE DATA PIPELINE ==========")
        print(f"Source orders       : {orders.count()}")
        print(f"Silver valid orders : {silver.count()}")
        print(f"Daily sales rows    : {daily.count()}")
        print(f"Product sales rows  : {products_gold.count()}")
        print(f"Quality checks      : {checks}")
        print(f"Output directory    : {OUTPUT}")
        print("Pipeline status     : SUCCESS")
        print("==============================================")

    finally:
        spark.stop()
