# load_dim_geo.py
from pathlib import Path
import sys
import pandas as pd

# Allow importing from python/ directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

from transformation.transform_geography import build_dim_geography
from utils.db_connection import get_engine


def load_dim_geography():

    # 1. Load raw dataset (matching path)
    RAW_DATA = PROJECT_ROOT / "data" / "raw" / "olist"

    raw_geo = pd.read_csv(RAW_DATA / "olist_geolocation_dataset.csv")

    # 2. Call function
    dim_geo = build_dim_geography(raw_geo)

    # 3. DB Engine & Load
    engine = get_engine()

    dim_geo.to_sql(name="DimGeography", con=engine, if_exists="append", index=False)

    print(f"Successfully loaded {len(dim_geo)} rows into DimGeography!")
    


if __name__ == "__main__":

    print("Loading DimGeography into SQL Server...")
    load_dim_geography()