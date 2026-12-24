"""Features: build the model-ready table. Split before fitting anything (see Topic 6)."""

import pandas as pd
import numpy as np


def build_feature_table(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["total_rooms"] = out["bedrooms"] + out["bathrooms"]
    out["area_per_bedroom"] = (out["area_sqft"] / out["bedrooms"]).round(1)
    out["listed_month"] = out["listed_date"].dt.month
    out["distance_band"] = pd.cut(
        out["distance_to_center_km"],
        bins=[0, 5, 15, np.inf],
        right=False,
        labels=["near", "mid", "far"],
    ).astype("object").fillna("unknown")
    out["log_price"] = np.log1p(out["price_pkr"])
    leak_columns = ["listing_id", "price_per_sqft"]
    return out.drop(columns=[column for column in leak_columns if column in out.columns])
