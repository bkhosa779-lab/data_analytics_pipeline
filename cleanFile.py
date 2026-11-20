import pandas as pd
import re


def clean_file(file_path):
    try:
        db = pd.read_csv(file_path)
    except pd.errors.EmptyDataError as error:
        raise ValueError("CSV file is empty.") from error

    if db.empty:
        raise ValueError("CSV file is empty.")

    # Standardize column names
    db.columns = (
        db.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )

    if db.columns.duplicated().any():
        raise ValueError("Column names are duplicated after standardization.")

    required_columns = {"customer_id", "amount", "created_at", "count"}
    missing_columns = required_columns.difference(db.columns)
    if missing_columns:
        raise ValueError(f"CSV is missing required columns: {sorted(missing_columns)}")

    # Trim whitespace and remove control characters from text values
    text_columns = db.select_dtypes(include=["object", "string"]).columns
    for column in text_columns:
        db[column] = db[column].map(
            lambda value: re.sub(r"[\x00-\x1f\x7f]", "", value).strip().lower()
            if isinstance(value, str)
            else value
        )

    # Remove duplicates after normalizing text, so equivalent rows match
    db = db.drop_duplicates()

    # Drop rows without a customer ID
    db = db.dropna(subset=["customer_id"])

    # Convert data types; unparseable values become missing
    db["amount"] = pd.to_numeric(db["amount"], errors="coerce")
    db["created_at"] = pd.to_datetime(db["created_at"], errors="coerce")
    db["count"] = pd.to_numeric(db["count"], errors="coerce")

    db.to_csv("cleaned.csv", index=False)
    return db
