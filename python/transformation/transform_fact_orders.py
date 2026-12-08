import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import text

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

from utils.db_connection import get_engine


RAW = PROJECT_ROOT / "data" / "raw" / "olist"


def build_fact_order_items(engine):

    items = pd.read_csv(
        RAW / "olist_order_items_dataset.csv"
    )

    orders = pd.read_csv(
        RAW / "olist_orders_dataset.csv",
        usecols=[
            "order_id",
            "order_purchase_timestamp"
        ]
    )

    # Get the sales date from Orders
    items = items.merge(
        orders,
        on="order_id",
        how="left"
    )

    # Convert date
    items["order_purchase_timestamp"] = pd.to_datetime(
        items["order_purchase_timestamp"],
        errors="coerce"
    )

    # Get surrogate keys from dimensions
    products = pd.read_sql(
        "SELECT ProductKey, ProductID FROM DimProduct",
        engine
    )

    sellers = pd.read_sql(
        "SELECT SellerKey, SellerID FROM DimSeller",
        engine
    )

    dates = pd.read_sql(
        "SELECT DateKey, FullDate FROM DimDate",
        engine
    )

    # Product lookup
    items = items.merge(
        products,
        left_on="product_id",
        right_on="ProductID",
        how="left"
    )

    # Seller lookup
    items = items.merge(
        sellers,
        left_on="seller_id",
        right_on="SellerID",
        how="left"
    )

    dates = pd.read_sql(
    "SELECT DateKey, FullDate FROM DimDate",
    engine
)

    # Make both sides the same datatype
    dates["FullDate"] = pd.to_datetime(
        dates["FullDate"],
        errors="coerce"
    ).dt.normalize()

    items["FullDate"] = (
        items["order_purchase_timestamp"]
        .dt.normalize()
    )

    # Date lookup
    items = items.merge(
        dates,
        on="FullDate",
        how="left"
)

    # Select fact columns
    fact = items[
        [
            "order_id",
            "order_item_id",
            "ProductKey",
            "SellerKey",
            "DateKey",
            "price",
            "freight_value"
        ]
    ].copy()

    fact = fact.rename(columns={
        "order_id": "OrderID",
        "order_item_id": "OrderItemID",
        "price": "Price",
        "freight_value": "FreightValue"
    })

    return fact


if __name__ == "__main__":

    engine = get_engine()

    fact = build_fact_order_items(engine)

    print("\nFACT ORDER ITEMS")
    print("=" * 100)

    print(fact.head())

    print("\nRows:", len(fact))

    print("\nNulls:")
    print(fact.isnull().sum())

    print("\nDuplicate OrderID + OrderItemID:")

    print(
        fact.duplicated(
            subset=["OrderID", "OrderItemID"]
        ).sum()
    )
    # Validate OrderID against Orders
    orders_check = pd.read_csv(
        RAW / "olist_orders_dataset.csv",
        usecols=["order_id"]
    )

    missing_orders = ~fact["OrderID"].isin(orders_check["order_id"])

    print("\nOrders missing from FactOrderItems source:")
    print(missing_orders.sum())