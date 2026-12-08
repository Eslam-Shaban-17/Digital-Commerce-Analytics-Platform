import pandas as pd
from pathlib import Path

RAW_DATA = Path("data/raw/marketing_funnel")

mql = pd.read_csv(
    RAW_DATA / "olist_marketing_qualified_leads_dataset.csv"
)

deals = pd.read_csv(
    RAW_DATA / "olist_closed_deals_dataset.csv"
)

print("MQL rows:", len(mql))
print("Unique MQL IDs:", mql["mql_id"].nunique())

print("\nClosed deals:", len(deals))
print("Unique MQL IDs:", deals["mql_id"].nunique())

missing_mql = (
    deals.loc[
        ~deals["mql_id"].isin(mql["mql_id"]),
        "mql_id"
    ].nunique()
)

print(
    "\nClosed deals with missing MQL:",
    missing_mql
)

print(
    "Duplicate MQL IDs:",
    mql["mql_id"].duplicated().sum()
)

print(
    "Duplicate closed-deal MQL IDs:",
    deals["mql_id"].duplicated().sum()
)