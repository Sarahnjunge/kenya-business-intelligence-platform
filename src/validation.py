from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {
    "orders": {"order_id", "customer_id", "order_status", "order_purchase_timestamp"},
    "items": {"order_id", "order_item_id", "product_id", "price", "freight_value"},
    "customers": {"customer_id", "customer_unique_id", "customer_city", "customer_state"},
    "products": {"product_id", "product_category_name"},
}

def validate_source_tables(tables: dict[str, pd.DataFrame]) -> list[str]:
    errors = []
    for name, required in REQUIRED_COLUMNS.items():
        if name not in tables:
            errors.append(f"Missing required table: {name}")
            continue
        missing = required - set(tables[name].columns)
        if missing:
            errors.append(f"{name}: missing required columns {sorted(missing)}")
    if errors:
        raise ValueError("Source validation failed:\\n- " + "\\n- ".join(errors))
    return [f"{name}: {len(df):,} rows" for name, df in tables.items()]

def check_unique_non_null(df: pd.DataFrame, column: str, table: str) -> None:
    if df[column].isna().any():
        raise ValueError(f"{table}.{column} contains null values")
    if df[column].duplicated().any():
        raise ValueError(f"{table}.{column} contains duplicate values")
