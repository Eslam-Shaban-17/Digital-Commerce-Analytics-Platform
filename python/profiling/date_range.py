from pathlib import Path
from sqlite3 import Date
from matplotlib import dates
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA = PROJECT_ROOT / "data" / "raw"


# DATE_COLUMNS = {
#     "olist/orders": [
#         "order_purchase_timestamp",
#         "order_approved_at",
#         "order_delivered_carrier_date",
#         "order_delivered_customer_date",
#         "order_estimated_delivery_date",
#     ],
#     "olist/order_items": [
#         "shipping_limit_date",
#     ],
#     "olist/order_reviews": [
#         "review_creation_date",
#         "review_answer_timestamp",
#     ],
#     "marketing_funnel": [
#         "first_contact_date",
#         "won_date",
#     ],
# }


import pandas as pd

from pathlib import Path
import pandas as pd


def get_project_date_range(raw_data_path):
    global_min_date = None
    global_max_date = None

    # All CSV files inside raw_data_path and its subfolders
    csv_files = Path(raw_data_path).rglob("*.csv")

    for file in csv_files:

        df = pd.read_csv(file)

        # Look at every column
        for column in df.columns:

            # Only try columns that look like date/time columns
            if any(keyword in column.lower()
                   for keyword in ["date", "timestamp", "time"]):

                # dates = pd.to_datetime(
                #     df[column],
                #     errors="coerce"
                # )
                if column == "timestamp":
                    dates = pd.to_datetime(
                        df[column],
                        unit="ms",
                        errors="coerce"
                    )
                else:
                    dates = pd.to_datetime(
                        df[column],
                        errors="coerce"
                )

                # Skip columns that contain no valid dates
                if dates.notna().sum() == 0:
                    continue

                min_date = dates.min()
                max_date = dates.max()

                print(
                    f"{file.name:<45}"
                    f"{column:<40}"
                    f"{min_date} → {max_date}"
                )

                # Update project-wide MIN
                if (
                    global_min_date is None
                    or min_date < global_min_date
                ):
                    global_min_date = min_date

                # Update project-wide MAX
                if (
                    global_max_date is None
                    or max_date > global_max_date
                ):
                    global_max_date = max_date

    return global_min_date, global_max_date


def generate_dim_date(start_date, end_date):

    dates = pd.date_range(
        start=start_date.normalize(),
        end=end_date.normalize(),
        freq="D"
    )

    dim_date = pd.DataFrame({
        "DateKey": dates.strftime("%Y%m%d").astype(int),
        "FullDate": dates.date,

        "Year": dates.year,
        "QuarterNumber": dates.quarter,
        "QuarterName": "Q" + dates.quarter.astype(str),

        "MonthNumber": dates.month,
        "MonthName": dates.month_name(),

        "DayOfMonth": dates.day,
        "DayOfWeek": dates.dayofweek + 1,
        "DayName": dates.day_name(),

        "WeekOfYear": dates.isocalendar().week.astype(int),

        "IsWeekend": dates.dayofweek >= 5
    })

    return dim_date


# def get_date_range(folder, columns):
#     csv_files = list(folder.glob("*.csv"))

#     global_min_date = None
#     global_max_date = None

#     for file in csv_files:
#         df = pd.read_csv(file)

#         for column in columns:
#             if column in df.columns:
#                 dates = pd.to_datetime(df[column], errors="coerce")

#                 min_date = dates.min()
#                 max_date = dates.max()

#                 print(
#                     f"{file.name:<45} "
#                     f"{column:<40} "
#                     f"{min_date} → {max_date}"
#                 )

#                 # Update global range
#                 if pd.notna(min_date):
#                     if global_min_date is None or min_date < global_min_date:
#                         global_min_date = min_date

#                 if pd.notna(max_date):
#                     if global_max_date is None or max_date > global_max_date:
#                         global_max_date = max_date


#     print(f"Global Date Range: {global_min_date} → {global_max_date}")    
#     return global_min_date, global_max_date

def main():

# version 1 for returning Date Range
    # print("\nDATE RANGE ANALYSIS")
    # print("=" * 110)

    # get_date_range(
    #     RAW_DATA / "olist",
    #     DATE_COLUMNS["olist/orders"]
    # )

    # get_date_range(
    #     RAW_DATA / "olist",
    #     DATE_COLUMNS["olist/order_items"]
    # )

    # get_date_range(
    #     RAW_DATA / "olist",
    #     DATE_COLUMNS["olist/order_reviews"]
    # )

    # get_date_range(
    #     RAW_DATA / "marketing_funnel",
    #     DATE_COLUMNS["marketing_funnel"]
    # )
    # investigate that 2020 date rather than blindly extending the calendar.
    # df = pd.read_csv(
    #     RAW_DATA / "olist" / "olist_order_items_dataset.csv"
    # )

    # df["shipping_limit_date"] = pd.to_datetime(
    #     df["shipping_limit_date"]
    # )

    # print(
    #     df.nlargest(10, "shipping_limit_date")[
    #         ["order_id", "shipping_limit_date"]
    #     ]
    # )

    # RAW_DATA = Path("data/raw")

    # min_date, max_date = get_project_date_range(RAW_DATA)

    # print("\n" + "=" * 100)
    # print("PROJECT DATE RANGE")
    # print("=" * 100)

    # print(f"Min Date: {min_date}")
    # print(f"Max Date: {max_date}")

    min_date, max_date = get_project_date_range(RAW_DATA)

    print("\n" + "=" * 100)
    print("PROJECT DATE RANGE")
    print("=" * 100)
    print(f"Min Date: {min_date}")
    print(f"Max Date: {max_date}")

    dim_date = generate_dim_date(
        min_date,
        max_date
    )

    print("\nDIM DATE")
    print("=" * 100)
    print(dim_date.head())
    print(dim_date.tail())

    print(f"\nRows: {len(dim_date)}")

if __name__ == "__main__":
    main()