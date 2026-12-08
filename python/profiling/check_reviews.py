import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW = PROJECT_ROOT / "data" / "raw" / "olist"


orders = pd.read_csv(
    RAW / "olist_orders_dataset.csv"
)

print("ORDER PROFILING")
print("=" * 100)

# Basic information
print("Rows:", len(orders))
print("Unique Order IDs:", orders["order_id"].nunique())
print("Unique Customer IDs:", orders["customer_id"].nunique())

# Missing values
print("\nMissing Values:")
print(orders.isnull().sum())

# Duplicate rows
print("\nDuplicate Rows:")
print(orders.duplicated().sum())

# Duplicate Order IDs
print("\nDuplicate Order IDs:")
print(
    orders["order_id"].duplicated().sum()
)

# Orders per customer
orders_per_customer = (
    orders.groupby("customer_id")
    .size()
)

print("\nCustomers with multiple orders:")
print(
    (orders_per_customer > 1).sum()
)

print("\nMaximum orders for one customer:")
print(
    orders_per_customer.max()
)

# Order status distribution
print("\nOrder Status Distribution:")
print(
    orders["order_status"]
    .value_counts()
    .sort_index()
)

# Date validation
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

print("\nInvalid Dates:")

for column in date_columns:
    print(
        column,
        ":",
        orders[column].isna().sum()
    )

# Date ranges
print("\nDate Ranges:")

for column in date_columns:
    print(
        column,
        ":",
        orders[column].min(),
        "->",
        orders[column].max()
    )

# Customer relationship validation
print("\nOrders with missing CustomerID:")
print(
    orders["customer_id"].isna().sum()
)

# Order status examples
print("\nOrder Statuses:")
print(
    orders["order_status"].unique()
)

# Sample data
print("\nSample Orders:")
print(
    orders[
        [
            "order_id",
            "customer_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ].head(10)
)