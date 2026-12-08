import pandas as pd
from pathlib import Path


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW = PROJECT_ROOT / "data" / "raw" / "website_events"


# Load both parts
part1 = pd.read_csv(
    RAW / "item_properties_part1.csv"
)

part2 = pd.read_csv(
    RAW / "item_properties_part2.csv"
)


# Combine parts
properties = pd.concat(
    [part1, part2],
    ignore_index=True
)


print("WEBSITE ITEM PROPERTIES PROFILING")
print("=" * 100)


# ---------------------------------------------------------
# 1. Basic Information
# ---------------------------------------------------------

print("\nRows:")
print(len(properties))

print("\nColumns:")
print(list(properties.columns))


# ---------------------------------------------------------
# 2. Unique Values
# ---------------------------------------------------------

print("\nUnique Items:")
print(properties["itemid"].nunique())

print("\nUnique Properties:")
print(properties["property"].nunique())


# ---------------------------------------------------------
# 3. Missing Values
# ---------------------------------------------------------

print("\nMissing Values:")
print(properties.isnull().sum())


# ---------------------------------------------------------
# 4. Duplicate Rows
# ---------------------------------------------------------

print("\nDuplicate Rows:")
print(properties.duplicated().sum())


# ---------------------------------------------------------
# 5. Property Distribution
# ---------------------------------------------------------

print("\nTop Properties:")
print(
    properties["property"]
    .value_counts()
    .head(20)
)


# ---------------------------------------------------------
# 6. Values per Property
# ---------------------------------------------------------

values_per_property = (
    properties
    .groupby("property")["value"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nTop Properties by Number of Distinct Values:")
print(
    values_per_property.head(20)
)


# ---------------------------------------------------------
# 7. Item Property History
# ---------------------------------------------------------

properties["timestamp"] = pd.to_datetime(
    properties["timestamp"],
    unit="ms",
    errors="coerce"
)

print("\nInvalid Timestamps:")
print(properties["timestamp"].isna().sum())
4
print("\nTimestamp Range:")
print(
    properties["timestamp"].min(),
    "->",
    properties["timestamp"].max()
)


# ---------------------------------------------------------
# 8. Property Records per Item
# ---------------------------------------------------------

records_per_item = (
    properties
    .groupby("itemid")
    .size()
)

print("\nItems with Multiple Property Records:")
print(
    (records_per_item > 1).sum()
)

print("\nMaximum Property Records for One Item:")
print(
    records_per_item.max()
)


# ---------------------------------------------------------
# 9. Duplicate Item + Property + Timestamp
# ---------------------------------------------------------

print("\nDuplicate Item + Property + Timestamp:")

print(
    properties.duplicated(
        subset=[
            "itemid",
            "property",
            "timestamp"
        ]
    ).sum()
)


# ---------------------------------------------------------
# 10. Sample Data
# ---------------------------------------------------------

print("\nSample Item Properties:")
print(properties.head(20))