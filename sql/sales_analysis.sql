-- Daily sales
SELECT order_date, COUNT(DISTINCT order_id) AS order_count,
       SUM(recognized_revenue) AS total_revenue
FROM silver_orders GROUP BY order_date ORDER BY order_date;

-- Revenue by category
SELECT category, SUM(recognized_revenue) AS total_revenue
FROM silver_orders GROUP BY category ORDER BY total_revenue DESC;
