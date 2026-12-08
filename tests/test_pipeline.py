from src.transformations.transform import build_silver_orders, build_gold_tables

def sample_frames(spark):
    orders = spark.createDataFrame([
        ("O1","C1","P1","2026-01-01",2,10.0,"COMPLETED"),
        ("O2","C1","P1","2026-01-02",1,10.0,"CANCELLED")],
        ["order_id","customer_id","product_id","order_date","quantity","unit_price","status"])
    customers = spark.createDataFrame([("C1","Asha","Bengaluru")], ["customer_id","customer_name","city"])
    products = spark.createDataFrame([("P1","Keyboard","Electronics")], ["product_id","product_name","category"])
    return orders, customers, products

def test_completed_revenue_and_cancelled_zero(spark):
    silver = build_silver_orders(*sample_frames(spark))
    result = {r["order_id"]: r["recognized_revenue"] for r in silver.collect()}
    assert result == {"O1": 20.0, "O2": 0.0}

def test_gold_product_aggregation(spark):
    silver = build_silver_orders(*sample_frames(spark))
    _, gold = build_gold_tables(silver)
    row = gold.first()
    assert row["units_ordered"] == 3
    assert row["total_revenue"] == 20.0
