from pathlib import Path
import sys
import pandas as pd
from sqlalchemy import create_engine



PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

RAW_DATA = PROJECT_ROOT / "data" / "raw" / "olist"

from utils.db_connection import get_engine


def build_dim_customer():

    customers = pd.read_csv(
        RAW_DATA / "olist_customers_dataset.csv"
    )

    dim_customer = (
        customers[
            [
                "customer_unique_id",
                "customer_city",
                "customer_state",
                "customer_zip_code_prefix"
            ]
        ]
        .drop_duplicates("customer_unique_id")
        .rename(columns={
            "customer_unique_id": "CustomerUniqueID",
            "customer_city": "CustomerCity",
            "customer_state": "CustomerState",
            "customer_zip_code_prefix": "CustomerZipCode"
        })
    )

    dim_customer["StartDate"] = pd.Timestamp("1900-01-01")
    dim_customer["EndDate"] = pd.NaT
    dim_customer["IsCurrent"] = True

    return dim_customer

# Load DimCustomer into SQL Server 
engine = get_engine()


def load_dim_customer(df, engine):

    df.to_sql(
        "DimCustomer",
        engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(df)} rows into DimCustomer")

if __name__ == "__main__":

    # Validate before loading
    # dim_customer = build_dim_customer()

    # print(dim_customer.head())
    # print("\nRows:", len(dim_customer))
    # print(
    #     "Unique CustomerUniqueID:",
    #     dim_customer["CustomerUniqueID"].nunique()
    # )

    # print("\nNulls:")
    # print(dim_customer.isnull().sum())

    # Next: Load DimCustomer into SQL Server
    dim_customer = build_dim_customer()

    load_dim_customer(
        dim_customer,
        engine)

