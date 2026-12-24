"""Clean: one small function per problem, chained in clean_all. Log each decision in DECISIONS.md."""

import pandas as pd


def clean_all(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    if "furnished" in out.columns:
        out["furnishing"] = out["furnished"]
    if "has_parking" in out.columns:
        out["parking"] = out["has_parking"]
    out = out.drop_duplicates(subset=["listing_id"], keep="first")
    out["listed_date"] = pd.to_datetime(out["listed_date"], errors="coerce")
    numeric = [
        "area_sqft", "bedrooms", "bathrooms", "age_years",
        "distance_to_center_km", "price_pkr",
    ]
    for column in numeric:
        out[column] = pd.to_numeric(out[column], errors="coerce")
    out["city"] = out["city"].astype("string").str.strip().str.title()
    out["furnishing"] = out["furnishing"].astype("string").str.strip().str.title()
    out["parking"] = out["parking"].astype("string").str.strip().str.title()
    out = out.dropna(subset=["listed_date", "area_sqft", "bedrooms", "price_pkr"])
    out["bathrooms"] = out["bathrooms"].fillna(out["bedrooms"])
    out["age_years"] = out["age_years"].fillna(out["age_years"].median())
    out["distance_to_center_km"] = out["distance_to_center_km"].fillna(
        out["distance_to_center_km"].median()
    )
    out["furnishing"] = out["furnishing"].fillna("Unknown")
    out["parking"] = out["parking"].fillna("No")
    return out.reset_index(drop=True)
