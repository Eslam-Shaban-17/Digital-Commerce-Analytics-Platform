import pandas as pd
from pathlib import Path


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW = PROJECT_ROOT / "data" / "raw" / "website_events"


# Load data
events = pd.read_csv(RAW / "events.csv")


print("WEBSITE FUNNEL ANALYSIS")
print("=" * 100)


# ---------------------------------------------------------
# 1. Basic Event Counts
# ---------------------------------------------------------

event_counts = events["event"].value_counts()

views = event_counts.get("view", 0)
add_to_cart = event_counts.get("addtocart", 0)
transactions = event_counts.get("transaction", 0)


print("\nEvent Counts:")
print("Views:", views)
print("Add to Cart:", add_to_cart)
print("Transactions:", transactions)


# ---------------------------------------------------------
# 2. Event-Level Conversion Rates
# ---------------------------------------------------------

print("\nEvent-Level Conversion Rates:")

print(
    "View -> Add to Cart:",
    round(add_to_cart / views * 100, 2),
    "%"
)

print(
    "Add to Cart -> Transaction:",
    round(transactions / add_to_cart * 100, 2),
    "%"
)

print(
    "View -> Transaction:",
    round(transactions / views * 100, 2),
    "%"
)


# ---------------------------------------------------------
# 3. Visitor-Level Funnel
# ---------------------------------------------------------

visitor_events = events.groupby("visitorid")["event"].agg(
    lambda x: set(x)
)


view_visitors = visitor_events[
    visitor_events.apply(lambda x: "view" in x)
]

cart_visitors = visitor_events[
    visitor_events.apply(lambda x: "addtocart" in x)
]

transaction_visitors = visitor_events[
    visitor_events.apply(lambda x: "transaction" in x)
]


views_visitors_count = len(view_visitors)
cart_visitors_count = len(cart_visitors)
transaction_visitors_count = len(transaction_visitors)


print("\nVisitor-Level Funnel:")
print("Visitors with View:", views_visitors_count)
print("Visitors with Add to Cart:", cart_visitors_count)
print("Visitors with Transaction:", transaction_visitors_count)


# ---------------------------------------------------------
# 4. Visitor-Level Conversion Rates
# ---------------------------------------------------------

print("\nVisitor-Level Conversion Rates:")

print(
    "View -> Add to Cart:",
    round(
        cart_visitors_count / views_visitors_count * 100,
        2
    ),
    "%"
)

print(
    "Add to Cart -> Transaction:",
    round(
        transaction_visitors_count / cart_visitors_count * 100,
        2
    ),
    "%"
)

print(
    "View -> Transaction:",
    round(
        transaction_visitors_count / views_visitors_count * 100,
        2
    ),
    "%"
)


# ---------------------------------------------------------
# 5. Visitor Behavior Patterns
# ---------------------------------------------------------

print("\nVisitor Behavior Patterns:")

print(
    "Visitors with only View:",
    sum(
        visitor_events.apply(
            lambda x: x == {"view"}
        )
    )
)

print(
    "Visitors with View + Add to Cart:",
    sum(
        visitor_events.apply(
            lambda x: "view" in x and "addtocart" in x
        )
    )
)

print(
    "Visitors with Transaction:",
    transaction_visitors_count
)


# ---------------------------------------------------------
# 6. Chronological Visitor-Level Funnel
# ---------------------------------------------------------

print("\nChronological Visitor-Level Funnel:")
print("=" * 100)


# Make sure events are ordered chronologically
events = events.sort_values(
    ["visitorid", "timestamp"]
).copy()



# Get the first timestamp for each event type per visitor
first_event = events.groupby(
    ["visitorid", "event"]
)["timestamp"].min().unstack()


# ---------------------------------------------------------
# View -> Add to Cart -> Transaction
# ---------------------------------------------------------

# Visitor must have a View
chronological_view = first_event["view"].notna()


# Add to Cart must happen AFTER View
chronological_cart = (
    chronological_view
    & first_event["addtocart"].notna()
    & (
        first_event["addtocart"]
        > first_event["view"]
    )
)


# Transaction must happen AFTER Add to Cart
chronological_transaction = (
    chronological_cart
    & first_event["transaction"].notna()
    & (
        first_event["transaction"]
        > first_event["addtocart"]
    )
)


# Counts
chronological_view_count = chronological_view.sum()
chronological_cart_count = chronological_cart.sum()
chronological_transaction_count = chronological_transaction.sum()


print("Visitors with View:")
print(chronological_view_count)

print("\nVisitors with Add to Cart AFTER View:")
print(chronological_cart_count)

print("\nVisitors with Transaction AFTER Add to Cart:")
print(chronological_transaction_count)


# ---------------------------------------------------------
# Chronological Conversion Rates
# ---------------------------------------------------------

print("\nChronological Conversion Rates:")

print(
    "View -> Add to Cart:",
    round(
        chronological_cart_count
        / chronological_view_count
        * 100,
        2
    ),
    "%"
)

print(
    "Add to Cart -> Transaction:",
    round(
        chronological_transaction_count
        / chronological_cart_count
        * 100,
        2
    ),
    "%"
)

print(
    "View -> Transaction:",
    round(
        chronological_transaction_count
        / chronological_view_count
        * 100,
        2
    ),
    "%"
)
