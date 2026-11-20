import pandas as pd
from cleanFile import clean_file

db = clean_file("input.csv")
# Example amount categories; change the thresholds to match your needs
db["amount_category"] = pd.cut(
    db["amount"],
    bins=[-float("inf"), 50, 200, float("inf")],
    labels=["low", "medium", "high"],
)

# Create a month column for grouping or filtering
db["created_month"] = db["created_at"].dt.to_period("M")

# Example: select high-amount records from 2025
requested_data = db.loc[
    (db["amount_category"] == "high")
    & (db["created_at"].dt.year == 2025),
    ["customer_id", "amount", "created_at", "amount_category"],
]