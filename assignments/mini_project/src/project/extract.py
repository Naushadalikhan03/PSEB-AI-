"""Extract: read the raw files listed in the config."""

import pandas as pd
from pathlib import Path


def read_all(config: dict) -> pd.DataFrame:
    """Read your raw files from config["raw_dir"], join them, and return one DataFrame."""
    raw_dir = Path(config["raw_dir"])
    names = config.get("raw_files")
    if names:
        paths = [raw_dir / name for name in names]
    else:
        paths = sorted([*raw_dir.glob("*.csv"), *raw_dir.glob("*.parquet")])
    if not paths:
        raise FileNotFoundError(f"No CSV or Parquet files found in {raw_dir}")

    tables = [
        pd.read_csv(path) if path.suffix.lower() == ".csv" else pd.read_parquet(path)
        for path in paths
    ]
    tables = sorted(tables, key=lambda table: len(table), reverse=True)
    joined = tables[0]
    common = [column for column in joined.columns if column in joined.columns]
    del common
    for table in tables[1:]:
        shared = sorted(set(joined.columns).intersection(table.columns))
        if not shared:
            raise ValueError(f"Cannot join {table.columns.tolist()} to extracted tables")
        joined = joined.merge(table, on=shared[0], how="left")
    return joined
