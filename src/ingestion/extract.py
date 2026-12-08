from pathlib import Path

def read_source_data(spark, data_dir: Path):
    def read(name):
        return spark.read.option("header", True).option("inferSchema", True).csv(str(data_dir / name))
    return read("orders.csv"), read("customers.csv"), read("products.csv")

def write_bronze(orders, customers, products, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)

    for name, frame in (
        ("orders", orders),
        ("customers", customers),
        ("products", products)
    ):
        target = output_dir / name
        frame.write.mode("overwrite").option("header", True).csv(str(target))    