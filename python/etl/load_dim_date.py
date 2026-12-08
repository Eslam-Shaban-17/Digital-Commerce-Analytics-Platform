import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path
import sys


# Allow importing from python/ directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

from transformation.transform_date import get_project_date_range, generate_dim_date
from utils.db_connection import get_engine


# Load DimDate into SQL Server
engine = get_engine()


def load_dim_date(df, engine):

    df.to_sql(
        "DimDate",
        engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(df)} rows into DimDate")


if __name__ == "__main__":

    # Fix: Reference RAW_DATA from PROJECT_ROOT
    RAW_DATA = PROJECT_ROOT / "data" / "raw"

    min_date, max_date = get_project_date_range(RAW_DATA)

    dim_date = generate_dim_date(
        min_date,
        max_date
    )

    load_dim_date(dim_date, engine)
    # import pyodbc
    # print(pyodbc.drivers())
