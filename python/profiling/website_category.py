
import pandas as pd
from pathlib import Path


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW = PROJECT_ROOT / "data" / "raw" / "website_events"


# Load data
category_tree = pd.read_csv(
    RAW / "category_tree.csv"
)


print("WEBSITE CATEGORY TREE PROFILING")
print("=" * 100)


# ---------------------------------------------------------
# 1. Basic Information
# ---------------------------------------------------------

print("\nRows:")
print(len(category_tree))

print("\nColumns:")
print(list(category_tree.columns))


# ---------------------------------------------------------
# 2. Missing Values
# ---------------------------------------------------------

print("\nMissing Values:")
print(category_tree.isnull().sum())


# ---------------------------------------------------------
# 3. Duplicate Rows
# ---------------------------------------------------------

print("\nDuplicate Rows:")
print(category_tree.duplicated().sum())


# ---------------------------------------------------------
# 4. Unique Categories
# ---------------------------------------------------------

print("\nUnique Category IDs:")
print(category_tree["categoryid"].nunique())

print("\nUnique Parent IDs:")
print(category_tree["parentid"].nunique())


# ---------------------------------------------------------
# 5. Root Categories
# ---------------------------------------------------------

root_categories = category_tree[
    category_tree["parentid"].isna()
]

print("\nRoot Categories:")
print(len(root_categories))

print(root_categories.head(20))


# ---------------------------------------------------------
# 6. Categories with Multiple Children
# ---------------------------------------------------------

children_per_parent = (
    category_tree
    .groupby("parentid")
    .size()
    .sort_values(ascending=False)
)

print("\nMaximum Children for One Parent:")
print(children_per_parent.max())


# ---------------------------------------------------------
# 7. Orphan Categories
# ---------------------------------------------------------

category_ids = set(category_tree["categoryid"])

orphan_categories = category_tree[
    category_tree["parentid"].notna()
    & ~category_tree["parentid"].isin(category_ids)
]

print("\nOrphan Categories:")
print(len(orphan_categories))

print(orphan_categories.head(20))


# ---------------------------------------------------------
# 8. Self-Referencing Categories
# ---------------------------------------------------------

self_referencing = category_tree[
    category_tree["categoryid"]
    == category_tree["parentid"]
]

print("\nSelf-Referencing Categories:")
print(len(self_referencing))

print(self_referencing)


# ---------------------------------------------------------
# 9. Sample Data
# ---------------------------------------------------------

print("\nSample Categories:")
print(category_tree.head(20))

