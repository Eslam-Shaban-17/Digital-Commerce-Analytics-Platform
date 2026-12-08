from pathlib import Path
import pandas as pd


# --------------------------------------------------
# Configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DATA = PROJECT_ROOT / "data" / "raw"


# --------------------------------------------------
# Profiling Function
# --------------------------------------------------

def profile_csv(file_path):
    print("\n" + "=" * 80)
    print(f"FILE: {file_path.name}")
    print("=" * 80)

    df = pd.read_csv(file_path)

    print(f"\nRows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    missing = df.isnull().sum()

    missing_percentage = (
        df.isnull().mean() * 100
    )

    missing_report = pd.DataFrame({
        "missing_count": missing,
        "missing_percentage": missing_percentage
    })

    print(
        missing_report[
            missing_report["missing_count"] > 0
        ]
    )

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nSample:")
    print(df.head())

    return df


# --------------------------------------------------
# Find CSV Files
# --------------------------------------------------

def main():

    csv_files = list(RAW_DATA.rglob("*.csv"))

    print(f"Found {len(csv_files)} CSV files.")

    for file in csv_files:
        profile_csv(file)


if __name__ == "__main__":
    main()