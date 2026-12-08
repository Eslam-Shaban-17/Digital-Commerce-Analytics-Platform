import sys

import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine

from python.utils.db_connection import get_engine


PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

RAW_DATA = PROJECT_ROOT / "data" / "raw" / "olist"



def build_dim_seller():

    sellers = pd.read_csv(
        RAW_DATA / "olist_sellers_dataset.csv"
    )

    dim_seller = sellers.rename(columns={
        "seller_id": "SellerID",
        "seller_zip_code_prefix": "SellerZipCode",
        "seller_city": "SellerCity",
        "seller_state": "SellerState"
    })

    return dim_seller


def load_dim_seller(df, engine):

    df.to_sql(
        "DimSeller",
        engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(df)} rows into DimSeller")


if __name__ == "__main__":

    engine = get_engine()

    dim_seller = build_dim_seller()

    print("Rows:", len(dim_seller))
    print("Unique SellerID:", dim_seller["SellerID"].nunique())

    load_dim_seller(dim_seller, engine)