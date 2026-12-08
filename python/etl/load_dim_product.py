import sys

import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))


RAW_DATA = PROJECT_ROOT / "data" / "raw" / "olist"

from utils.db_connection import get_engine



def build_dim_product():

    products = pd.read_csv(
        RAW_DATA / "olist_products_dataset.csv"
    )

    dim_product = products.rename(columns={
        "product_id": "ProductID",
        "product_category_name": "ProductCategoryName",
        "product_name_lenght": "ProductNameLength",
        "product_description_lenght": "ProductDescriptionLength",
        "product_photos_qty": "ProductPhotosQty",
        "product_weight_g": "ProductWeightG",
        "product_length_cm": "ProductLengthCm",
        "product_height_cm": "ProductHeightCm",
        "product_width_cm": "ProductWidthCm"
    })

    return dim_product



# Next: Load DimProduct into SQL Server

engine = get_engine()


def load_dim_product(df, engine):

    df.to_sql(
        "DimProduct",
        engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(df)} rows into DimProduct")

if __name__ == "__main__":


# validate product
    # dim_product = build_dim_product()

    # print(dim_product.head())

    # print("\nRows:", len(dim_product))

    # print(
    #     "Unique ProductID:",
    #     dim_product["ProductID"].nunique()
    # )

    # print("\nNulls:")
    # print(dim_product.isnull().sum())

    #
    dim_product = build_dim_product()

    load_dim_product(
        dim_product,
        engine
        )
    