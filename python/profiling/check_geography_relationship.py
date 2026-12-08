import pandas as pd
from pathlib import Path

RAW_DATA = Path("data/raw/olist")

geo = pd.read_csv(
    RAW_DATA / "olist_geolocation_dataset.csv"
)

customers = pd.read_csv(
    RAW_DATA / "olist_customers_dataset.csv"
)

sellers = pd.read_csv(
    RAW_DATA / "olist_sellers_dataset.csv"
)

# Unique ZIPs from geography
geo_zips = set(
    geo["geolocation_zip_code_prefix"]
)

customer_zips = set(
    customers["customer_zip_code_prefix"]
)

seller_zips = set(
    sellers["seller_zip_code_prefix"]
)

missing_customer_zips = customer_zips - geo_zips
missing_seller_zips = seller_zips - geo_zips

print(
    "Customer ZIPs missing from geography:",
    len(missing_customer_zips)
)

print(
    "Seller ZIPs missing from geography:",
    len(missing_seller_zips)
)

print("Missing customer ZIPs:")
print(sorted(missing_customer_zips))

print("\nMissing seller ZIPs:")
print(sorted(missing_seller_zips))