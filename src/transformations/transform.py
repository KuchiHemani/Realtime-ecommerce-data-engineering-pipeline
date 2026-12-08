from pyspark.sql import functions as F

VALID_STATUSES = ["COMPLETED", "CANCELLED", "RETURNED"]

def build_silver_orders(orders, customers, products):
    clean = (orders
        .withColumn("order_id", F.trim(F.col("order_id").cast("string")))
        .withColumn("customer_id", F.trim(F.col("customer_id").cast("string")))
        .withColumn("product_id", F.trim(F.col("product_id").cast("string")))
        .withColumn("status", F.upper(F.trim(F.col("status"))))
        .withColumn("quantity", F.col("quantity").cast("int"))
        .withColumn("unit_price", F.col("unit_price").cast("double"))
        .withColumn("order_date", F.to_date("order_date"))
        .dropDuplicates(["order_id"])
        .filter(F.col("order_id").isNotNull() & (F.col("order_id") != ""))
        .filter(F.col("customer_id").isNotNull() & F.col("product_id").isNotNull())
        .filter(F.col("quantity") > 0)
        .filter(F.col("unit_price") >= 0)
        .filter(F.col("status").isin(VALID_STATUSES))
        .filter(F.col("order_date").isNotNull()))
    joined = (clean.join(customers.select("customer_id", "customer_name", "city"), "customer_id", "inner")
              .join(products.select("product_id", "product_name", "category"), "product_id", "inner"))
    return joined.withColumn("recognized_revenue",
        F.when(F.col("status") == "COMPLETED", F.round(F.col("quantity") * F.col("unit_price"), 2))
         .otherwise(F.lit(0.0)))

def build_gold_tables(silver):
    daily = (silver.groupBy("order_date").agg(
        F.countDistinct("order_id").alias("order_count"),
        F.sum("recognized_revenue").alias("total_revenue")).orderBy("order_date"))
    product = (silver.groupBy("product_id", "product_name", "category").agg(
        F.sum("quantity").alias("units_ordered"),
        F.sum("recognized_revenue").alias("total_revenue")).orderBy(F.desc("total_revenue")))
    return daily, product
