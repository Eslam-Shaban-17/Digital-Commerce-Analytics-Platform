import pandas as pd
from pathlib import Path


RAW_DATA = Path("data/raw/olist")

products = pd.read_csv(
    RAW_DATA / "olist_products_dataset.csv"
)

order_items = pd.read_csv(
    RAW_DATA / "olist_order_items_dataset.csv"
)


print("Products:", len(products))
print(
    "Unique product_id:",
    products["product_id"].nunique()
)

print("\nOrder Items:", len(order_items))
print(
    "Unique product_id in order_items:",
    order_items["product_id"].nunique()
)


missing_products = (
    order_items.loc[
        ~order_items["product_id"].isin(
            products["product_id"]
        ),
        "product_id"
    ]
    .nunique()
)

print(
    "\nProduct IDs missing from product table:",
    missing_products
)

print(
    "\nDuplicate product_id:",
    products["product_id"].duplicated().sum()
)