"""Replace these with real tests of your cleaning, validation and feature functions."""

import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from project import load  # noqa: E402
from project import clean, extract, features, validate  # noqa: E402


def test_save_round_trip(tmp_path):
    path = load.save(pd.DataFrame({"a": [1, 2]}), tmp_path / "x.parquet")
    frame = pd.read_csv(path) if path.suffix == ".csv" else pd.read_parquet(path)
    assert frame["a"].tolist() == [1, 2]


@pytest.fixture
def frame():
    return pd.DataFrame({
        "listing_id": ["A1", "A1", "A2"],
        "city": [" Lahore ", "Lahore", "Karachi"],
        "area_sqft": [1000, 1000, 1500],
        "bedrooms": [3, 3, 4],
        "bathrooms": [2, 2, 3],
        "age_years": [5, 5, 10],
        "distance_to_center_km": [6, 6, 12],
        "furnishing": ["fully", "fully", "unfurnished"],
        "parking": ["yes", "yes", "no"],
        "listed_date": ["2025-01-10", "2025-01-10", "2025-02-10"],
        "price_pkr": [10_000_000, 10_000_000, 18_000_000],
    })


def test_clean_deduplicates_and_normalizes(frame):
    cleaned = clean.clean_all(frame)
    assert len(cleaned) == 2
    assert cleaned["city"].tolist() == ["Lahore", "Karachi"]


def test_validation_accepts_clean_and_rejects_duplicates(frame):
    assert validate.check(clean.clean_all(frame)) == []
    assert "duplicate listing_id" in validate.check(frame)


def test_feature_table_adds_model_features(frame):
    feature_table = features.build_feature_table(clean.clean_all(frame))
    assert {"total_rooms", "area_per_bedroom", "listed_month", "distance_band", "log_price"} <= set(
        feature_table.columns
    )
    assert "listing_id" not in feature_table.columns


def test_extract_join(tmp_path):
    (tmp_path / "left.csv").write_text(
        "listing_id,city\n1,Lahore\n2,Karachi\n", encoding="utf-8"
    )
    (tmp_path / "city_info.csv").write_text(
        "city,population\nLahore,13000000\nKarachi,16000000\n", encoding="utf-8"
    )
    joined = extract.read_all({"raw_dir": str(tmp_path)})
    assert len(joined) == 2
    assert "population" in joined.columns
