import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT / "python"))

from utils.db_connection import get_engine


RAW = PROJECT_ROOT / "data" / "raw" / "olist"


def build_fact_reviews(engine):

    reviews = pd.read_csv(
        RAW / "olist_order_reviews_dataset.csv"
    )

    dates = pd.read_sql(
        "SELECT DateKey, FullDate FROM DimDate",
        engine
    )

    # Convert dates to the same datatype
    dates["FullDate"] = pd.to_datetime(
        dates["FullDate"],
        errors="coerce"
    ).dt.normalize()

    reviews["review_creation_date"] = pd.to_datetime(
        reviews["review_creation_date"],
        errors="coerce"
    ).dt.normalize()

    reviews["review_answer_timestamp"] = pd.to_datetime(
        reviews["review_answer_timestamp"],
        errors="coerce"
    ).dt.normalize()

    # Creation DateKey
    reviews = reviews.merge(
        dates.rename(columns={
            "FullDate": "ReviewCreationDate",
            "DateKey": "ReviewCreationDateKey"
        }),
        left_on="review_creation_date",
        right_on="ReviewCreationDate",
        how="left"
    )

    # Answer DateKey
    reviews = reviews.merge(
        dates.rename(columns={
            "FullDate": "ReviewAnswerDate",
            "DateKey": "ReviewAnswerDateKey"
        }),
        left_on="review_answer_timestamp",
        right_on="ReviewAnswerDate",
        how="left"
    )

    fact = reviews[
        [
            "review_id",
            "order_id",
            "review_score",
            "review_comment_title",
            "review_comment_message",
            "ReviewCreationDateKey",
            "ReviewAnswerDateKey"
        ]
    ].copy()

    fact = fact.rename(columns={
        "review_id": "ReviewID",
        "order_id": "OrderID",
        "review_score": "ReviewScore",
        "review_comment_title": "ReviewCommentTitle",
        "review_comment_message": "ReviewCommentMessage"
    })

    return fact


def load_fact_reviews(fact, engine):

    fact.to_sql(
        "FactReviews",
        engine,
        if_exists="append",
        index=False,
        chunksize=5000
    )

    print("\nFactReviews loaded successfully.")


if __name__ == "__main__":

    engine = get_engine()

    fact = build_fact_reviews(engine)

    print("\nFACT REVIEWS")
    print("=" * 100)

    print(fact.head())

    print("\nRows:", len(fact))

    print("\nNulls:")
    print(fact.isnull().sum())

    print("\nDuplicate OrderID + ReviewID:")
    print(
    fact.duplicated(
        subset=["OrderID", "ReviewID"]
    ).sum()
)

    print("\nMissing Creation DateKey:")
    print(fact["ReviewCreationDateKey"].isnull().sum())

    print("\nMissing Answer DateKey:")
    print(fact["ReviewAnswerDateKey"].isnull().sum())

    load_fact_reviews(fact, engine)