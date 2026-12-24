"""Validate: return a list of problems; an empty list means the data can go on."""

import pandas as pd


def check(df: pd.DataFrame) -> list[str]:
    """Check required columns, duplicates on your key, value ranges and missing values."""
    required = [
        "listing_id", "city", "area_sqft", "bedrooms", "bathrooms", "age_years",
        "distance_to_center_km", "listed_date", "price_pkr",
    ]
    required += ["furnishing"] if "furnishing" in df.columns else ["furnished"]
    required += ["parking"] if "parking" in df.columns else ["has_parking"]
    problems = []
    missing = [column for column in required if column not in df.columns]
    if missing:
        return [f"missing columns: {', '.join(missing)}"]
    if df["listing_id"].duplicated().any():
        problems.append("duplicate listing_id")
    numeric_ranges = {
        "area_sqft": (100, 10000),
        "bedrooms": (1, 10),
        "bathrooms": (1, 10),
        "age_years": (0, 100),
        "distance_to_center_km": (0, 100),
        "price_pkr": (100000, 1000000000),
    }
    for column, (low, high) in numeric_ranges.items():
        numeric = pd.to_numeric(df[column], errors="coerce")
        if numeric.isna().any():
            problems.append(f"missing or invalid {column}")
        elif ((numeric < low) | (numeric > high)).any():
            problems.append(f"{column} outside expected range")
    if df["listed_date"].isna().any():
        problems.append("missing or invalid listed_date")
    return problems
