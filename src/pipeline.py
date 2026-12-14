import pandas as pd
import duckdb
from src.config import RAW_DIR, PROCESSED_DIR, DB_PATH, REQUIRED_FILES, OPTIONAL_FILES
from src.validation import validate_source_tables, check_unique_non_null

def load_csvs() -> dict[str, pd.DataFrame]:
    tables = {}
    for name, filename in {**REQUIRED_FILES, **OPTIONAL_FILES}.items():
        path = RAW_DIR / filename
        if path.exists():
            tables[name] = pd.read_csv(path)
        elif name in REQUIRED_FILES:
            raise FileNotFoundError(
                f"Missing {path}. Download the Olist dataset and place {filename} in data/raw/."
            )
    return tables

def build_orders(t: dict[str, pd.DataFrame]) -> pd.DataFrame:
    orders = t["orders"].copy()
    items = t["items"].copy()
    customers = t["customers"].copy()
    validate_source_tables(t)
    check_unique_non_null(orders, "order_id", "orders")
    check_unique_non_null(customers, "customer_id", "customers")

    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"], errors="coerce"
    )
    for col in ["order_delivered_customer_date", "order_estimated_delivery_date"]:
        if col in orders:
            orders[col] = pd.to_datetime(orders[col], errors="coerce")

    items["price"] = pd.to_numeric(items["price"], errors="coerce").fillna(0)
    items["freight_value"] = pd.to_numeric(items["freight_value"], errors="coerce").fillna(0)
    item_agg = items.groupby("order_id", as_index=False).agg(
        item_revenue=("price", "sum"),
        freight_value=("freight_value", "sum"),
        item_count=("order_item_id", "count"),
        product_count=("product_id", "nunique"),
    )
    result = orders.merge(item_agg, on="order_id", how="left")
    result = result.merge(
        customers[["customer_id", "customer_unique_id", "customer_city", "customer_state"]],
        on="customer_id", how="left", validate="many_to_one"
    )
    result[["item_revenue", "freight_value", "item_count", "product_count"]] = (
        result[["item_revenue", "freight_value", "item_count", "product_count"]].fillna(0)
    )
    result["gross_order_value"] = result["item_revenue"] + result["freight_value"]
    result["purchase_month"] = result["order_purchase_timestamp"].dt.to_period("M").astype("string")
    result["delivery_days"] = (
        result["order_delivered_customer_date"] - result["order_purchase_timestamp"]
    ).dt.total_seconds() / 86400
    return result

def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    tables = load_csvs()
    for message in validate_source_tables(tables):
        print(message)
    orders = build_orders(tables)
    orders.to_parquet(PROCESSED_DIR / "fact_orders.parquet", index=False)

    con = duckdb.connect(str(DB_PATH))
    con.register("orders_df", orders)
    con.execute("CREATE OR REPLACE TABLE fact_orders AS SELECT * FROM orders_df")
    for name, df in tables.items():
        if name == "orders":
            continue
        con.register(f"{name}_df", df)
        con.execute(f"CREATE OR REPLACE TABLE {name} AS SELECT * FROM {name}_df")
    con.close()
    print(f"Built {len(orders):,} order records")
    print(f"DuckDB warehouse: {DB_PATH}")

if __name__ == "__main__":
    main()
