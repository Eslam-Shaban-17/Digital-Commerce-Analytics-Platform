import pandas as pd
from pathlib import Path


# =========================
# Configuration
# =========================

FILE_PATH = Path("data/raw/olist/olist_orders_dataset.csv")


# =========================
# Load Data
# =========================

df = pd.read_csv(FILE_PATH)


print("=" * 60)
print("ORDERS DATASET PROFILE")
print("=" * 60)


# =========================
# Basic Information
# =========================

print(f"\nRows: {len(df):,}")
print(f"Columns: {len(df.columns)}")

print("\nColumns:")
print(df.columns.tolist())


# =========================
# Duplicate Check
# =========================

print("\n" + "=" * 60)
print("DUPLICATES")
print("=" * 60)

print(f"Duplicate rows: {df.duplicated().sum():,}")
print(f"Duplicate OrderID: {df['order_id'].duplicated().sum():,}")


# =========================
# Missing Values
# =========================

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

missing = df.isnull().sum()

for column, count in missing.items():
    if count > 0:
        percentage = count / len(df) * 100
        print(f"{column}: {count:,} ({percentage:.2f}%)")


# =========================
# Order ID Uniqueness
# =========================

print("\n" + "=" * 60)
print("ORDER ID")
print("=" * 60)

print(f"Unique OrderID: {df['order_id'].nunique():,}")
print(f"Rows == Unique OrderID: {len(df) == df['order_id'].nunique()}")


# =========================
# Customer Relationship
# =========================

print("\n" + "=" * 60)
print("CUSTOMER RELATIONSHIP")
print("=" * 60)

print(f"Unique CustomerID: {df['customer_id'].nunique():,}")
print(f"Missing CustomerID: {df['customer_id'].isnull().sum():,}")


# =========================
# Order Status
# =========================

print("\n" + "=" * 60)
print("ORDER STATUS")
print("=" * 60)

print(df["order_status"].value_counts(dropna=False))


# =========================
# Date Columns
# =========================

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

print("\n" + "=" * 60)
print("DATE RANGES")
print("=" * 60)

for column in date_columns:

    dates = pd.to_datetime(df[column], errors="coerce")

    print(f"\n{column}")
    print(f"  Min: {dates.min()}")
    print(f"  Max: {dates.max()}")
    print(f"  Null after parsing: {dates.isnull().sum():,}")


# =========================
# Date Sequence Validation
# =========================

print("\n" + "=" * 60)
print("DATE SEQUENCE VALIDATION")
print("=" * 60)

purchase = pd.to_datetime(df["order_purchase_timestamp"], errors="coerce")
approved = pd.to_datetime(df["order_approved_at"], errors="coerce")
carrier = pd.to_datetime(df["order_delivered_carrier_date"], errors="coerce")
delivered = pd.to_datetime(df["order_delivered_customer_date"], errors="coerce")
estimated = pd.to_datetime(df["order_estimated_delivery_date"], errors="coerce")

print(
    "Approved before Purchase:",
    (approved < purchase).sum()
)

print(
    "Carrier before Purchase:",
    (carrier < purchase).sum()
)

print(
    "Delivered before Purchase:",
    (delivered < purchase).sum()
)

print(
    "Delivered before Carrier:",
    (delivered < carrier).sum()
)

print(
    "Estimated before Purchase:",
    (estimated < purchase).sum()
)


# =========================
# Customer -> Orders
# =========================

print("\n" + "=" * 60)
print("CUSTOMER ORDER DISTRIBUTION")
print("=" * 60)

orders_per_customer = df.groupby("customer_id")["order_id"].count()

print(f"Customers: {orders_per_customer.shape[0]:,}")
print(f"Max orders per customer_id: {orders_per_customer.max()}")
print(
    f"Customers with >1 order: "
    f"{(orders_per_customer > 1).sum():,}"
)


# =========================
# Final
# =========================

print("\n" + "=" * 60)
print("PROFILE COMPLETE")
print("=" * 60)