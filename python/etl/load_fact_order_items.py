import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import text

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

from utils.db_connection import get_engine
from transformation.transform_fact_orders import build_fact_order_items

RAW = PROJECT_ROOT / "data" / "raw" / "olist"

def load_fact_order_items(engine, fact):
    # Load the fact table into the database
    fact.to_sql(
        "FactOrderItems",
        engine,
        if_exists="append",
        index=False
    )
    print(f"Loaded {len(fact)} rows into FactOrderItems")

if __name__ == "__main__":

    engine = get_engine()

    fact = build_fact_order_items(engine)

    load_fact_order_items(engine, fact)
