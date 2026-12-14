import pandas as pd

def repeat_customer_rate(orders: pd.DataFrame) -> float:
    \"\"\"Share of represented customers with at least two distinct orders.\"\"\"
    if orders.empty:
        return 0.0
    counts = orders.groupby("customer_unique_id")["order_id"].nunique()
    return float((counts >= 2).sum() / len(counts))

def cohort_retention(orders: pd.DataFrame) -> pd.DataFrame:
    \"\"\"Return cohort retention matrix; rows=cohort month, columns=months since first order.\"\"\"
    cols = {"customer_unique_id", "order_id", "order_purchase_timestamp"}
    if orders.empty or not cols.issubset(orders.columns):
        return pd.DataFrame()
    df = orders[list(cols)].dropna().drop_duplicates(["customer_unique_id", "order_id"]).copy()
    df["purchase_month"] = pd.to_datetime(df["order_purchase_timestamp"]).dt.to_period("M")
    first = df.groupby("customer_unique_id")["purchase_month"].min().rename("cohort_month")
    df = df.join(first, on="customer_unique_id")
    df["cohort_index"] = (
        (df["purchase_month"].dt.year - df["cohort_month"].dt.year) * 12
        + (df["purchase_month"].dt.month - df["cohort_month"].dt.month)
    )
    counts = df.groupby(["cohort_month", "cohort_index"])["customer_unique_id"].nunique().unstack(fill_value=0)
    cohort_sizes = counts.iloc[:, 0]
    return counts.div(cohort_sizes, axis=0).round(4)

def on_time_delivery_rate(orders: pd.DataFrame) -> float:
    delivered = orders[
        (orders["order_status"] == "delivered")
        & orders["order_delivered_customer_date"].notna()
        & orders["order_estimated_delivery_date"].notna()
    ]
    if delivered.empty:
        return 0.0
    actual = pd.to_datetime(delivered["order_delivered_customer_date"])
    estimated = pd.to_datetime(delivered["order_estimated_delivery_date"])
    return float((actual <= estimated).mean())
