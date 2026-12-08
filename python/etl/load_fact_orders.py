import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

from utils.db_connection import get_engine


RAW = PROJECT_ROOT / "data" / "raw" / "olist"

def build_fact_orders(engine):

    orders = pd.read_csv(
        RAW / "olist_orders_dataset.csv"
    )

    customers_raw = pd.read_csv(
        RAW / "olist_customers_dataset.csv"
    )

    customers = pd.read_sql(
        """
        SELECT CustomerKey, CustomerUniqueID
        FROM DimCustomer
        """,
        engine
    )

    dates = pd.read_sql(
        "SELECT DateKey, FullDate FROM DimDate",
        engine
    )

    # Convert dates to the same datatype
    dates["FullDate"] = pd.to_datetime(
        dates["FullDate"],
        errors="coerce"
    ).dt.normalize()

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
        ).dt.normalize()

    # --------------------------------------------------
    # CustomerKey
    # --------------------------------------------------

    # Orders.customer_id
    #     -> customers.customer_id
    #     -> customers.customer_unique_id
    orders = orders.merge(
        customers_raw[
            [
                "customer_id",
                "customer_unique_id"
            ]
        ],
        on="customer_id",
        how="left"
    )

    # customer_unique_id
    #     -> DimCustomer.CustomerUniqueID
    orders = orders.merge(
        customers,
        left_on="customer_unique_id",
        right_on="CustomerUniqueID",
        how="left"
    )

    # --------------------------------------------------
    # Purchase DateKey
    # --------------------------------------------------

    orders = orders.merge(
        dates.rename(columns={
            "FullDate": "PurchaseDate",
            "DateKey": "PurchaseDateKey"
        }),
        left_on="order_purchase_timestamp",
        right_on="PurchaseDate",
        how="left"
    )

    # --------------------------------------------------
    # Approved DateKey
    # --------------------------------------------------

    orders = orders.merge(
        dates.rename(columns={
            "FullDate": "ApprovedDate",
            "DateKey": "ApprovedDateKey"
        }),
        left_on="order_approved_at",
        right_on="ApprovedDate",
        how="left"
    )

    # --------------------------------------------------
    # Delivered Carrier DateKey
    # --------------------------------------------------

    orders = orders.merge(
        dates.rename(columns={
            "FullDate": "DeliveredCarrierDate",
            "DateKey": "DeliveredCarrierDateKey"
        }),
        left_on="order_delivered_carrier_date",
        right_on="DeliveredCarrierDate",
        how="left"
    )

    # --------------------------------------------------
    # Delivered Customer DateKey
    # --------------------------------------------------

    orders = orders.merge(
        dates.rename(columns={
            "FullDate": "DeliveredCustomerDate",
            "DateKey": "DeliveredCustomerDateKey"
        }),
        left_on="order_delivered_customer_date",
        right_on="DeliveredCustomerDate",
        how="left"
    )

    # --------------------------------------------------
    # Estimated Delivery DateKey
    # --------------------------------------------------

    orders = orders.merge(
        dates.rename(columns={
            "FullDate": "EstimatedDeliveryDate",
            "DateKey": "EstimatedDeliveryDateKey"
        }),
        left_on="order_estimated_delivery_date",
        right_on="EstimatedDeliveryDate",
        how="left"
    )

    fact = orders[
        [
            "order_id",
            "CustomerKey",
            "PurchaseDateKey",
            "ApprovedDateKey",
            "DeliveredCarrierDateKey",
            "DeliveredCustomerDateKey",
            "EstimatedDeliveryDateKey",
            "order_status"
        ]
    ].copy()

    fact = fact.rename(columns={
        "order_id": "OrderID",
        "order_status": "OrderStatus"
    })

    return fact

def load_fact_orders(fact, engine):

    fact.to_sql(
        "FactOrders",
        engine,
        if_exists="append",
        index=False,
        chunksize=5000
    )

    print("\nFactOrders loaded successfully.")


if __name__ == "__main__":

    engine = get_engine()

    fact = build_fact_orders(engine)

    print("\nFACT ORDERS")
    print("=" * 100)

    print(fact.head())

    print("\nRows:", len(fact))

    print("\nNulls:")
    print(fact.isnull().sum())

    print("\nDuplicate OrderID:")
    print(
        fact["OrderID"].duplicated().sum()
    )

    print("\nMissing CustomerKey:")
    print(
        fact["CustomerKey"].isnull().sum()
    )

    print("\nMissing Purchase DateKey:")
    print(
        fact["PurchaseDateKey"].isnull().sum()
    )

    print("\nMissing Approved DateKey:")
    print(
        fact["ApprovedDateKey"].isnull().sum()
    )

    print("\nMissing Delivered Carrier DateKey:")
    print(
        fact["DeliveredCarrierDateKey"].isnull().sum()
    )

    print("\nMissing Delivered Customer DateKey:")
    print(
        fact["DeliveredCustomerDateKey"].isnull().sum()
    )

    print("\nMissing Estimated Delivery DateKey:")
    print(
        fact["EstimatedDeliveryDateKey"].isnull().sum()
    )

    load_fact_orders(fact, engine)