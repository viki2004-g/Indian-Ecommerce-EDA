"""Reusable cleaning pipeline for Indian E-Commerce Transactions.

Requires pandas >= 2.0 and numpy. No random operations are used.
Run: python data_cleaning.py --input RAW.csv --output CLEANED.csv
"""
import argparse
from pathlib import Path
import pandas as pd
import numpy as np

REQUIRED = {
    "transaction_id", "product_id", "product_category", "seller_rating",
    "customer_rating", "payment_mode", "transaction_date", "delivery_date",
    "return_date", "return_flag", "has_reviews", "loyalty_member",
    "product_price", "discount_percent", "final_price", "delivery_days",
    "shipping_cost", "return_reason", "session_duration_min", "gst_amount",
}


def load_data(path):
    """Read the raw CSV and check required columns."""
    df = pd.read_csv(path, low_memory=False)
    missing = REQUIRED.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df.empty:
        raise ValueError("Input dataset is empty.")
    return df


def remove_duplicates(df):
    """Remove exact duplicate rows, not merely repeated transaction IDs."""
    return df.drop_duplicates().copy()


def handle_missing_values(df):
    """Impute ratings by original category; retain missing delivery dates."""
    for col in ["seller_rating", "customer_rating"]:
        df[col] = df[col].fillna(
            df.groupby("product_category")[col].transform("median")
        )
    df["payment_mode"] = df["payment_mode"].fillna("Unknown")
    return df


def standardize_types(df):
    """Parse mixed dates and preserve nullable binary values."""
    for col in ["transaction_date", "delivery_date", "return_date"]:
        df[col] = pd.to_datetime(
            df[col], format="mixed", dayfirst=True, errors="coerce"
        )
    df["loyalty_member"] = df["loyalty_member"].map({"Yes": 1, "No": 0})
    cols = ["return_flag", "has_reviews", "loyalty_member"]
    df[cols] = df[cols].astype("Int8")
    return df


def clean_categories(df):
    """Uppercase object columns except two IDs, then trim whitespace."""
    cols = df.select_dtypes(include="object").columns
    for col in cols:
        if col not in ["transaction_id", "product_id"]:
            df[col] = df[col].str.upper()
        df[col] = df[col].str.strip()
    return df


def clean_dates(df):
    """Invalidate delivery dates preceding purchase dates."""
    invalid = df["delivery_date"] < df["transaction_date"]
    df.loc[invalid, "delivery_date"] = pd.NaT
    return df


def clean_prices(df):
    """Replace invalid discounts with category medians; recalculate prices."""
    valid = df["discount_percent"].between(0, 100)
    df.loc[~valid, "discount_percent"] = np.nan
    df["discount_percent"] = df["discount_percent"].fillna(
        df.groupby("product_category")["discount_percent"].transform("median")
    )
    df["final_price"] = df["product_price"] * (1 - df["discount_percent"] / 100)
    return df


def clean_delivery_days(df):
    """Recalculate delivery duration using corrected dates."""
    df["delivery_days"] = (df["delivery_date"] - df["transaction_date"]).dt.days
    return df


def clean_shipping(df):
    """Replace negative shipping costs with missing values, not zero."""
    df.loc[df["shipping_cost"] < 0, "shipping_cost"] = np.nan
    return df


def remove_negative_prices(df):
    """Remove records with negative product or final prices."""
    return df.loc[~((df["product_price"] < 0) | (df["final_price"] < 0))].copy()


def validate_data(df):
    """Report anomalies without silently changing audit-only fields."""
    checks = {
        "Duplicate transaction IDs": df["transaction_id"].duplicated().sum(),
        "Invalid delivery dates": (df["delivery_date"] < df["transaction_date"]).sum(),
        "Invalid or missing discounts": (~df["discount_percent"].between(0, 100)).sum(),
        "Negative product prices": (df["product_price"] < 0).sum(),
        "Negative final prices": (df["final_price"] < 0).sum(),
        "Negative shipping costs": (df["shipping_cost"] < 0).sum(),
        "Extreme session durations (>600 min)": (df["session_duration_min"] > 600).sum(),
        "Zero GST amounts": (df["gst_amount"] == 0).sum(),
        "Extreme product prices (>500000)": (df["product_price"] > 500000).sum(),
        "Return reason without return flag": (df["return_reason"].notna() & (df["return_flag"] == 0)).sum(),
        "Return date without return flag": (df["return_date"].notna() & (df["return_flag"] == 0)).sum(),
    }
    return pd.Series(checks, dtype="int64")


def clean_data(df):
    """Apply transformations in the original notebook order."""
    for step in (
        remove_duplicates, handle_missing_values, standardize_types,
        clean_categories, clean_dates, clean_prices, clean_delivery_days,
        clean_shipping, remove_negative_prices,
    ):
        df = step(df)
    return df


def save_data(df, path):
    """Export CSV without a dataframe index."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("Input and output must be different files.")
    if args.output.exists():
        parser.error("Output already exists; choose a new filename.")
    try:
        df = load_data(args.input)
        original_rows = len(df)
        df = clean_data(df)
        print(validate_data(df).to_string())
        print(f"Original rows: {original_rows:,}")
        print(f"Cleaned rows: {len(df):,}")
        print(f"Removed rows: {original_rows - len(df):,}")
        save_data(df, args.output)
        print(f"Saved: {args.output}")
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(1, f"Cleaning failed: {exc}\n")


if __name__ == "__main__":
    main()
