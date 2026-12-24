"""Assignment B3: clean a messy student survey (data/survey_dirty.csv).

Write each function, then `clean_survey` that chains them, and `validate_survey` that checks the
result. Record every decision in DECISIONS.md (graded by hand).

    uv run pytest -v
"""

import pandas as pd

CITY_ALIASES = {  # keep
    "lhr": "Lahore", "lahore": "Lahore", "khi": "Karachi", "karachi": "Karachi",
    "isb": "Islamabad", "islamabad": "Islamabad", "pindi": "Rawalpindi", "rawalpindi": "Rawalpindi",
    "faisalabad": "Faisalabad", "multan": "Multan", "peshawar": "Peshawar", "quetta": "Quetta",
}
TIMESTAMP_FORMATS = ["%Y-%m-%d %H:%M", "%d/%m/%Y %I:%M %p"]  # keep
MIN_AGE, MAX_AGE = 16, 60  # keep
COLUMNS = ["respondent_id", "timestamp", "email", "age", "city", "monthly_spend", "satisfaction",
           "would_recommend"]  # keep


def parse_timestamp(raw: pd.Series) -> pd.Series:
    """Parse both TIMESTAMP_FORMATS (the second is day-first with AM/PM). Anything else -> NaT."""
    first = pd.to_datetime(raw, format="%Y-%m-%d %H:%M", errors="coerce")
    second = pd.to_datetime(raw, format="%d/%m/%Y %I:%M %p", errors="coerce")
    return first.fillna(second)


def clean_email(raw: pd.Series) -> pd.Series:
    """Strip spaces and lower-case."""
    return raw.astype("string").str.strip().str.lower()


def clean_age(raw: pd.Series) -> pd.Series:
    """Take the number at the START of the text ("19 years" -> 19, "21.0" -> 21; "twenty" -> missing),
    then set ages outside MIN_AGE..MAX_AGE to missing. Return dtype "Int64".

    Hint: raw.astype("string").str.extract(r"^\\s*(\\d+(?:\\.\\d+)?)")[0], then pd.to_numeric.
    """
    numbers = raw.astype("string").str.extract(r"^\s*(\d+(?:\.\d+)?)")[0]
    ages = pd.to_numeric(numbers, errors="coerce").round().astype("Int64")
    return ages.mask((ages < MIN_AGE) | (ages > MAX_AGE))


def clean_city(raw: pd.Series) -> pd.Series:
    """Strip, lower-case and map through CITY_ALIASES; unknown -> missing."""
    normalized = raw.astype("string").str.strip().str.lower()
    return normalized.map(CITY_ALIASES).astype("string")


def parse_spend(raw: pd.Series) -> pd.Series:
    """Monthly spend in rupees as a float: "Rs 5,000" -> 5000, "28750" -> 28750, "3.5k" -> 3500.

    Remove "Rs", spaces and commas; a trailing "k" means thousands. Anything else -> missing.
    """
    text = raw.astype("string").str.strip().str.lower()
    text = text.str.replace(r"^rs\s*", "", regex=True).str.replace(",", "", regex=False)
    trailing_k = text.str.fullmatch(r"\d+(?:\.\d+)?k")
    values = pd.to_numeric(text.str.replace(r"k$", "", regex=True), errors="coerce")
    values = values.where(~trailing_k, values * 1000)
    return values.astype(float)


def clean_satisfaction(raw: pd.Series) -> pd.Series:
    """A whole number from 1 to 5: accept "4", "4 stars", "1 star". Anything else ("3.5", "7", "good",
    "") -> missing. Return dtype "Int64".

    Hint: raw.astype("string").str.extract(r"^\\s*([1-5])(?:\\s*stars?)?\\s*$")[0]
    """
    extracted = raw.astype("string").str.extract(r"^\s*([1-5])(?:\s*stars?)?\s*$")[0]
    return pd.to_numeric(extracted, errors="coerce").astype("Int64")


def clean_recommend(raw: pd.Series) -> pd.Series:
    """"Yes"/"yes"/"Y" -> "Yes", "No"/"no"/"N" -> "No", anything else -> missing."""
    normalized = raw.astype("string").str.strip().str.lower()
    return normalized.map({"yes": "Yes", "y": "Yes", "no": "No", "n": "No"}).astype("string")


def deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    """Drop exact duplicate rows, then keep only the LATEST response (by timestamp) for each email.

    Run this on data whose timestamp and email columns are already cleaned.
    """
    exact = df.drop_duplicates()
    latest = exact.sort_values(["email", "timestamp"]).drop_duplicates("email", keep="last")
    return latest.reset_index(drop=True)


def clean_survey(raw: pd.DataFrame) -> pd.DataFrame:
    """Apply every cleaner to its column, then deduplicate. Return the COLUMNS in order, sorted by
    respondent_id, with a fresh 0..n-1 index."""
    df = raw.copy()
    df["timestamp"] = parse_timestamp(df["timestamp"])
    df["email"] = clean_email(df["email"])
    df["age"] = clean_age(df["age"])
    df["city"] = clean_city(df["city"])
    df["monthly_spend"] = parse_spend(df["monthly_spend"])
    df["satisfaction"] = clean_satisfaction(df["satisfaction"])
    df["would_recommend"] = clean_recommend(df["would_recommend"])
    df = deduplicate(df)
    return df[COLUMNS].sort_values("respondent_id").reset_index(drop=True)


def validate_survey(df: pd.DataFrame) -> list[str]:
    """Return a list of problems ([] if clean). Check, in this order:

    - "missing columns" if any of COLUMNS is absent (and return straight away)
    - "duplicate emails" if any email appears more than once
    - "bad timestamps" if any timestamp is missing
    - "age out of range" if any non-missing age is outside MIN_AGE..MAX_AGE
    - "bad satisfaction" if any non-missing satisfaction is outside 1..5
    - "unknown city" if any non-missing city is not one of CITY_ALIASES' values
    """
    if any(column not in df.columns for column in COLUMNS):
        return ["missing columns"]
    problems = []
    if df["email"].duplicated().any():
        problems.append("duplicate emails")
    if df["timestamp"].isna().any():
        problems.append("bad timestamps")
    ages = pd.to_numeric(df["age"].dropna(), errors="coerce").dropna()
    if ages.lt(MIN_AGE).any() or ages.gt(MAX_AGE).any():
        problems.append("age out of range")
    satisfaction = df["satisfaction"].dropna()
    satisfaction_numeric = pd.to_numeric(satisfaction, errors="coerce")
    if satisfaction_numeric.lt(1).any() or satisfaction_numeric.gt(5).any():
        problems.append("bad satisfaction")
    known = set(CITY_ALIASES.values())
    if (~df["city"].dropna().isin(known)).any():
        problems.append("unknown city")
    return problems
