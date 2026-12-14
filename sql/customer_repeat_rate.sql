WITH customer_orders AS (
    SELECT customer_unique_id, count(DISTINCT order_id) AS order_count
    FROM fact_orders
    WHERE order_purchase_timestamp IS NOT NULL
    GROUP BY customer_unique_id
)
SELECT
    count(*) AS customers,
    count(*) FILTER (WHERE order_count >= 2) AS repeat_customers,
    count(*) FILTER (WHERE order_count >= 2) * 1.0 / nullif(count(*), 0) AS repeat_customer_rate
FROM customer_orders;
