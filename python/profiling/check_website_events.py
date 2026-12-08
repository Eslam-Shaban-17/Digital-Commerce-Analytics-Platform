import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW = PROJECT_ROOT / "data" / "raw" / "website_events"


events = pd.read_csv(
    RAW / "events.csv"
)

print("WEBSITE EVENTS PROFILING")
print("=" * 100)

# Basic information
print("Rows:", len(events))
print("Columns:", list(events.columns))

print("\nUnique Visitors:")
print(events["visitorid"].nunique())

print("\nUnique Items:")
print(events["itemid"].nunique())

# Missing values
print("\nMissing Values:")
print(events.isnull().sum())

# Duplicate rows
print("\nDuplicate Rows:")
print(events.duplicated().sum())

# Event type distribution
print("\nEvent Type Distribution:")
print(
    events["event"]
    .value_counts()
)

# Events per visitor
events_per_visitor = (
    events.groupby("visitorid")
    .size()
)

print("\nVisitors with multiple events:")
print(
    (events_per_visitor > 1).sum()
)

print("\nMaximum events for one visitor:")
print(
    events_per_visitor.max()
)

# Events per item
events_per_item = (
    events.groupby("itemid")
    .size()
)

print("\nItems with multiple events:")
print(
    (events_per_item > 1).sum()
)

print("\nMaximum events for one item:")
print(
    events_per_item.max()
)

# Timestamp validation
events["timestamp"] = pd.to_datetime(
    events["timestamp"],
    unit="ms",
    errors="coerce"
)

print("\nInvalid Timestamps:")
print(
    events["timestamp"].isna().sum()
)

# Timestamp range
print("\nTimestamp Range:")
print(
    events["timestamp"].min(),
    "->",
    events["timestamp"].max()
)

# Event + Visitor duplicates
print("\nDuplicate Visitor + Timestamp + Item + Event:")
print(
    events.duplicated(
        subset=[
            "visitorid",
            "timestamp",
            "itemid",
            "event"
        ]
    ).sum()
)

# Sample data
print("\nSample Events:")
print(
    events.head(10)
)

# --------profile those duplicates----------------
# Duplicate event details
duplicate_events = events[
    events.duplicated(
        subset=[
            "visitorid",
            "timestamp",
            "itemid",
            "event"
        ],
        keep=False
    )
].sort_values(
    [
        "visitorid",
        "timestamp",
        "itemid",
        "event"
    ]
)

print("\nDuplicate Event Examples:")
print(
    duplicate_events.head(20)
)

print("\nDuplicate Event Groups:")
print(
    duplicate_events.groupby(
        [
            "visitorid",
            "timestamp",
            "itemid",
            "event"
        ]
    ).size()
    .value_counts()
    .sort_index()
)

print(
    duplicate_events.groupby(
        ["visitorid", "timestamp", "itemid", "event"]
    )["transactionid"]
    .nunique(dropna=False)
    .value_counts()
)


# ---------------Cleaning rule---------------
events = events.drop_duplicates(
    subset=[
        "visitorid",
        "timestamp",
        "event",
        "itemid",
        "transactionid"
    ]
).copy()