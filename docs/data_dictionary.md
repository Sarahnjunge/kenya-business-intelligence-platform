# Source tables

The project expects the standard Olist CSV export.

- `orders`: order lifecycle timestamps and status
- `order_items`: item-level product, seller, price and freight
- `products`: product attributes and category
- `customers`: customer and location identifiers
- `order_payments`: payment type, installments and payment value
- `order_reviews`: review score and review timestamps
- `sellers`: seller identifiers and location
- `category_translation`: Portuguese-to-English category labels

The pipeline checks required columns before transformation. Some source columns are optional for the dashboard; missing optional fields are handled conservatively. Check dataset documentation and data licensing before redistribution.
