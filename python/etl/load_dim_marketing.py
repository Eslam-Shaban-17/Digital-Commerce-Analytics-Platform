# load_dim_marketing.py
from pathlib import Path
import sys

# Allow importing from python/ directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

from transformation.transform_marketing import build_dim_marketing
from utils.db_connection import get_engine

def load_marketing():
    print("Building DimMarketing DataFrame...")
    dim_marketing = build_dim_marketing()

    print("Connecting to SQL Server...")
    engine = get_engine()

    print("Loading data into SQL Server...")
    dim_marketing.to_sql(
        name="DimMarketing",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=1000
    )

    print(f"Successfully loaded {len(dim_marketing)} rows into DimMarketing!")


if __name__ == "__main__":
    load_marketing()