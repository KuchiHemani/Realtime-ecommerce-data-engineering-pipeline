SELECT customer_id, customer_name, city,
       COUNT(DISTINCT order_id) AS order_count,
       SUM(recognized_revenue) AS lifetime_revenue
FROM silver_orders
GROUP BY customer_id, customer_name, city
ORDER BY lifetime_revenue DESC;
