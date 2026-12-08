import pandas as pd
from pathlib import Path


RAW_DATA = Path("data/raw/olist")

payment = pd.read_csv(
    RAW_DATA / "olist_order_payments_dataset.csv"
)

print("Rows:", len(payment))



print(
    "Duplicate rows:",
    payment.duplicated().sum()
)


# print(
#     "check each row represent one order or not",
#     payment.groupby(['order_id']).count()
# )

# Check how many payment entries exist per order
payments_per_order = payment.groupby('order_id').size()

print(payments_per_order)
print("Max payments for a single order:", payments_per_order.max())
print("Orders with multiple payments:", (payments_per_order > 1).sum())