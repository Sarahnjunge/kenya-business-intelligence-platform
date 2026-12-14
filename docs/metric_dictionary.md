# Metric dictionary

| Metric | Definition | Calculation / caveat |
|---|---|---|
| Orders | Distinct orders with a valid purchase timestamp | Count distinct `order_id`; report status coverage |
| Item revenue | Sum of item prices | Excludes freight; not profit |
| Freight value | Sum of item freight values | Report separately from item revenue |
| Gross order value | Item revenue + freight | Transaction value proxy, not accounting revenue |
| Average order value | Item revenue / distinct orders | State whether cancelled/unavailable orders are excluded |
| Customers | Distinct customer IDs represented in orders | Customer ID is an order-level customer key in Olist |
| Repeat customer rate | Customers with 2+ distinct orders / customers with at least 1 order | Dataset-window measure; not a lifetime rate |
| Cohort retention | Customers from a first-purchase month who ordered in a later month / cohort size | Month 0 is 100%; later months depend on observation-window completeness |
| On-time delivery rate | Delivered orders delivered on/before estimated date / delivered orders with both dates | Excludes missing actual/estimated dates |
| Average delivery days | Mean days from purchase to customer delivery | Delivered orders with valid timestamps only |

## Important limitations
Olist does not supply full cost of goods, overhead, marketing spend, campaign attribution or customer acquisition costs. Consequently, **profit, contribution margin, CAC, LTV and marketing ROI are not computable without external data and explicit assumptions**. Do not label revenue as profit.
