import pandas as pd
from pathlib import Path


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

                # print(
                #     f"{file.name:<45}"
                #     f"{column:<40}"
                #     f"{min_date} → {max_date}"
                # )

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

    return pd.DataFrame({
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
