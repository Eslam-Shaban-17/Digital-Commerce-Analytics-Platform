import pandas as pd
from pathlib import Path


RAW = Path("data/raw/olist")


orders = pd.read_csv(RAW / "olist_orders_dataset.csv")
items = pd.read_csv(RAW / "olist_order_items_dataset.csv")
products = pd.read_csv(RAW / "olist_products_dataset.csv")
sellers = pd.read_csv(RAW / "olist_sellers_dataset.csv")


print("Order Items:", len(items))

print(
    "Items with missing OrderID:",
    (~items["order_id"].isin(orders["order_id"])).sum()
)

print(
    "Items with missing ProductID:",
    (~items["product_id"].isin(products["product_id"])).sum()
)

print(
    "Items with missing SellerID:",
    (~items["seller_id"].isin(sellers["seller_id"])).sum()
)