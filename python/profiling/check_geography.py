import pandas as pd
from pathlib import Path


RAW_DATA = Path("data/raw/olist")

geo = pd.read_csv(
    RAW_DATA / "olist_geolocation_dataset.csv"
)

print("Rows:", len(geo))

print(
    "Unique ZIP prefixes:",
    geo["geolocation_zip_code_prefix"].nunique()
)

print(
    "Duplicate rows:",
    geo.duplicated().sum()
)


# Check ZIP prefix -> multiple states
zip_states = (
    geo.groupby("geolocation_zip_code_prefix")["geolocation_state"]
    .nunique()
)

print(
    "\nZIP prefixes mapped to multiple states:",
    (zip_states > 1).sum()
)


# Check ZIP prefix -> multiple cities
zip_cities = (
    geo.groupby("geolocation_zip_code_prefix")["geolocation_city"]
    .nunique()
)

print(
    "ZIP prefixes mapped to multiple cities:",
    (zip_cities > 1).sum()
)

#Next step: profile the 8 conflicting states
conflicts = (
    geo.groupby("geolocation_zip_code_prefix")["geolocation_state"]
    .nunique()
)

conflicting_zips = conflicts[conflicts > 1].index

print(
    geo[
        geo["geolocation_zip_code_prefix"].isin(conflicting_zips)
    ]
    .sort_values("geolocation_zip_code_prefix")
    .head(30)
)