import pandas as pd
from pathlib import Path

RAW_DATA = Path("data/raw/olist")

customers = pd.read_csv(
    RAW_DATA / "olist_customers_dataset.csv"
)

orders = pd.read_csv(
    RAW_DATA / "olist_orders_dataset.csv"
)

print("Customer rows:", len(customers))
print("Unique customer_id:", customers["customer_id"].nunique())
print("Unique customer_unique_id:", customers["customer_unique_id"].nunique())

print("\nOrders:", len(orders))
print("Unique order customer_id:", orders["customer_id"].nunique())
#--------------------------------------------
customer_mapping = (
    customers
    .groupby("customer_unique_id")["customer_id"]
    .nunique()
)
print("\nCustomer_unique_id → customer_id")
print(customer_mapping.value_counts().sort_index())


#Order customer_ids missing from customer table
missing_customers = (
    orders.loc[
        ~orders["customer_id"].isin(customers["customer_id"]),
        "customer_id"
    ].nunique()
)

print("Missing customer_ids:", missing_customers)