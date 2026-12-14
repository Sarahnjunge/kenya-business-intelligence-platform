-- Core monthly KPIs. Revenue is item value, excluding freight.
SELECT
    date_trunc('month', order_purchase_timestamp) AS purchase_month,
    count(DISTINCT order_id) AS orders,
    count(DISTINCT customer_unique_id) AS customers,
    sum(item_revenue) AS item_revenue,
    sum(freight_value) AS freight_value,
    sum(item_revenue) / nullif(count(DISTINCT order_id), 0) AS average_order_value
FROM fact_orders
WHERE order_purchase_timestamp IS NOT NULL
GROUP BY 1
ORDER BY 1;
