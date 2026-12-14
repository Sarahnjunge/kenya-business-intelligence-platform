import pandas as pd
from src.metrics import repeat_customer_rate, cohort_retention, on_time_delivery_rate

def test_repeat_customer_rate():
    df = pd.DataFrame({
        "customer_unique_id": ["a", "a", "b", "c", "c", "c"],
        "order_id": ["1", "2", "3", "4", "5", "6"],
    })
    assert repeat_customer_rate(df) == 2 / 3

def test_repeat_customer_rate_empty():
    assert repeat_customer_rate(pd.DataFrame()) == 0.0

def test_cohort_retention():
    df = pd.DataFrame({
        "customer_unique_id": ["a", "a", "b"],
        "order_id": ["1", "2", "3"],
        "order_purchase_timestamp": ["2024-01-02", "2024-02-02", "2024-01-10"],
    })
    result = cohort_retention(df)
    assert result.loc[pd.Period("2024-01", freq="M"), 0] == 1.0
    assert result.loc[pd.Period("2024-01", freq="M"), 1] == 0.5

def test_on_time_delivery_rate():
    df = pd.DataFrame({
        "order_status": ["delivered", "delivered", "canceled"],
        "order_delivered_customer_date": ["2024-01-02", "2024-01-05", None],
        "order_estimated_delivery_date": ["2024-01-03", "2024-01-04", None],
    })
    assert on_time_delivery_rate(df) == 0.5
