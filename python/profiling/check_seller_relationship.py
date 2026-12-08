import pandas as pd
from pathlib import Path


RAW_DATA = Path("data/raw/olist")

sellers = pd.read_csv(
    RAW_DATA / "olist_sellers_dataset.csv"
)

order_items = pd.read_csv(
    RAW_DATA / "olist_order_items_dataset.csv"
)

print("Sellers:", len(sellers))
print(
    "Unique seller_id:",
    sellers["seller_id"].nunique()
)

print("\nOrder Items:", len(order_items))
print(
    "Unique seller_id in order_items:",
    order_items["seller_id"].nunique()
)

missing_sellers = (
    order_items.loc[
        ~order_items["seller_id"].isin(
            sellers["seller_id"]
        ),
        "seller_id"
    ]
    .nunique()
)

print(
    "\nSeller IDs missing from seller table:",
    missing_sellers
)

print(
    "\nDuplicate seller_id:",
    sellers["seller_id"].duplicated().sum()
)