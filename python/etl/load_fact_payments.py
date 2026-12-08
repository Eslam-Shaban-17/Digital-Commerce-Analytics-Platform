import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

from utils.db_connection import get_engine


RAW = PROJECT_ROOT / "data" / "raw" / "olist"


def build_fact_payments():

    payments = pd.read_csv(
        RAW / "olist_order_payments_dataset.csv"
    )

    fact = payments[
        [
            "order_id",
            "payment_sequential",
            "payment_type",
            "payment_installments",
            "payment_value"
        ]
    ].copy()

    fact = fact.rename(columns={
        "order_id": "OrderID",
        "payment_sequential": "PaymentSequential",
        "payment_type": "PaymentType",
        "payment_installments": "PaymentInstallments",
        "payment_value": "PaymentValue"
    })

    return fact


def load_fact_payments(fact, engine):

    fact.to_sql(
        "FactPayments",
        engine,
        if_exists="append",
        index=False,
        chunksize=5000
    )

    print("\nFactPayments loaded successfully.")


if __name__ == "__main__":

    engine = get_engine()

    fact = build_fact_payments()

    print("\nFACT PAYMENTS")
    print("=" * 100)

    print(fact.head())

    print("\nRows:", len(fact))

    print("\nNulls:")
    print(fact.isnull().sum())

    print("\nDuplicate OrderID + PaymentSequential:")
    print(
        fact.duplicated(
            subset=["OrderID", "PaymentSequential"]
        ).sum()
    )

    load_fact_payments(fact, engine)