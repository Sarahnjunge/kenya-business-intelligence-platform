SELECT
    coalesce(ct.product_category_name_english, p.product_category_name, 'unknown') AS category,
    count(DISTINCT oi.order_id) AS orders,
    sum(oi.price) AS item_revenue,
    sum(oi.freight_value) AS freight_value,
    sum(oi.price) / nullif(count(DISTINCT oi.order_id), 0) AS revenue_per_order
FROM order_items oi
LEFT JOIN products p USING (product_id)
LEFT JOIN category_translation ct USING (product_category_name)
GROUP BY 1
ORDER BY item_revenue DESC;
