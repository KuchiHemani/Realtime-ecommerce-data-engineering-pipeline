def validate_orders(silver):
    checks = {
        "no_null_order_ids": silver.filter("order_id IS NULL").count() == 0,
        "no_duplicate_order_ids": silver.groupBy("order_id").count().filter("count > 1").count() == 0,
        "positive_quantities": silver.filter("quantity <= 0").count() == 0,
        "non_negative_prices": silver.filter("unit_price < 0").count() == 0,
        "valid_statuses": silver.filter("status NOT IN ('COMPLETED','CANCELLED','RETURNED')").count() == 0,
    }
    failed = [key for key, passed in checks.items() if not passed]
    if failed:
        raise ValueError(f"Data-quality checks failed: {failed}")
    return checks
