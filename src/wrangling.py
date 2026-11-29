# ---: imports
import polars as pl
import pandas as pd
from pathlib import Path


# ---: constants
CATEGORY_MAP = {
    "Fossil Gas": "Fossil",
    "Fossil Hard coal": "Fossil",
    "Fossil Brown coal/Lignite": "Fossil",
    "Fossil Coal-derived gas": "Fossil",
    "Fossil Oil": "Fossil",
    "Fossil Oil shale": "Fossil",
    "Fossil Peat": "Fossil",
    "Nuclear": "Nuclear",
    "Hydro Pumped Storage": "Hydro",
    "Hydro Run-of-river and poundage": "Hydro",
    "Hydro Water Reservoir": "Hydro",
    "Wind Onshore": "Wind",
    "Wind Offshore": "Wind",
    "Solar": "Solar",
}

CATEGORIES = ["Fossil", "Nuclear", "Hydro", "Wind", "Solar"]

CORE_COUNTRIES = [
    "Austria (AT).csv",
    "Belgium (BE).csv",
    "Czech Republic (CZ).csv",
    "France (FR).csv",
    "Germany (DE).csv",
    "Italy (IT).csv",
    "Netherlands (NL).csv",
    "Poland (PL).csv",
    "Spain (ES).csv",
    "Switzerland (CH).csv",
]

FREQUENCY_OPTIONS = {"daily", "monthly"}
SCOPE_OPTIONS = {"top10", "top5", "all"}
AGGREGATORS = {
    "daily": None,     # set after aggregate_daily is defined
    "monthly": None,   # set after aggregate_monthly is defined
}


# ---: audit
def audit_csvs(
    folder: str | Path,
    pattern: str = "*.csv",
    ignore_prefixes: tuple[str, ...] = ("._",),
    include_details: bool = False,
    verbose: bool = False,
) -> pl.DataFrame:
    """Audit CSV files: shape, empty/null columns, and status."""
    folder = Path(folder)

    if not folder.is_dir():
        raise NotADirectoryError(f"Folder not found: {folder}")

    files = sorted(
        f for f in folder.glob(pattern)
        if f.is_file() and not f.name.startswith(ignore_prefixes)
    )

    if verbose:
        print(f"Total files: {len(files)}\n")

    results = []

    for file in files:
        try:
            df = pl.read_csv(file, infer_schema_length=0)
            n_rows = df.height
            n_cols = df.width

            empty_cols: list[str] = []
            null_cols: list[tuple[str, int, int]] = []

            for col in df.columns:
                series = df[col]
                n_problems = series.null_count() + (series == "").sum()

                if n_problems == n_rows:
                    empty_cols.append(col)
                elif n_problems > 0:
                    null_cols.append((col, n_problems, n_rows))

            record = {
                "file": file.name,
                "rows": n_rows,
                "cols": n_cols,
                "empty_cols": len(empty_cols),
                "null_cols": len(null_cols),
                "status": "OK" if n_rows > 0 and n_cols > 1 else "PROBLEM",
            }

            if include_details:
                record["empty_cols_detail"] = "; ".join(empty_cols)
                record["null_cols_detail"] = "; ".join(
                    f"{c} ({p}/{t})" for c, p, t in null_cols
                )

            results.append(record)

        except Exception as e:
            record = {
                "file": file.name,
                "rows": 0,
                "cols": 0,
                "empty_cols": 0,
                "null_cols": 0,
                "status": f"ERROR: {type(e).__name__}",
            }
            if include_details:
                record["empty_cols_detail"] = ""
                record["null_cols_detail"] = str(e)
            results.append(record)

    return pl.DataFrame(results)


# ---: load
def load_country(file_path) -> pd.DataFrame:
    """Load a country CSV and coerce values to numeric."""
    df = pd.read_csv(
        file_path,
        index_col=0,
        parse_dates=True,
        low_memory=False,
        na_values=["", " ", "-", "N/A", "n/a", "NA", "na", "null", "NULL", "None", "nan", "NaN"],
    )

    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df.fillna(0)


# ---: aggregate
def aggregate_categories(df: pd.DataFrame) -> pd.DataFrame:
    """Group raw production columns into 5 categories."""
    columns_by_category = {cat: [] for cat in CATEGORIES}

    for col in df.columns:
        clean_name = col.replace("  - Actual Aggregated [MW]", "").strip()
        category = CATEGORY_MAP.get(clean_name)
        if category:
            columns_by_category[category].append(col)

    df_agg = pd.DataFrame(index=df.index)

    for category in CATEGORIES:
        cols = columns_by_category[category]
        if cols:
            df_agg[category] = df[cols].sum(axis=1, min_count=1)
        else:
            df_agg[category] = 0.0

    return df_agg


def aggregate_daily(df: pd.DataFrame) -> pd.DataFrame:
    """Resample to daily sums and add weekday column."""
    df_daily = df.resample("1D").sum(min_count=1)
    df_daily["weekday"] = df_daily.index.dayofweek
    return df_daily


def aggregate_monthly(df: pd.DataFrame) -> pd.DataFrame:
    """Resample to monthly sums (month start)."""
    return df.resample("1MS").sum(min_count=1)


AGGREGATORS["daily"] = aggregate_daily
AGGREGATORS["monthly"] = aggregate_monthly


# ---: selection
def extract_country_code(file_name: str) -> str:
    """Extract country code from file name like 'Austria (AT).csv'."""
    return file_name.split("(")[1].split(")")[0]


def select_files(
    audit_result: pl.DataFrame,
    scope: str = "top10",
    core_countries: list[str] = CORE_COUNTRIES,
) -> list[str]:
    """Pick files by scope, keeping only those marked OK in the audit."""
    if scope not in SCOPE_OPTIONS:
        raise ValueError(f"Invalid scope '{scope}'. Choose from {SCOPE_OPTIONS}.")

    ok_files = audit_result.filter(pl.col("status") == "OK")["file"].to_list()

    if scope == "all":
        return ok_files

    n_countries = 10 if scope == "top10" else 5
    return [f for f in core_countries[:n_countries] if f in ok_files]


# ---: pipeline
def load_country_frames(
    file_names: list[str],
    base_path: Path,
    frequency: str = "monthly",
) -> dict[str, pd.DataFrame]:
    """Load and aggregate each country file by frequency."""
    if frequency not in FREQUENCY_OPTIONS:
        raise ValueError(f"Invalid frequency '{frequency}'. Choose from {FREQUENCY_OPTIONS}.")

    aggregator = AGGREGATORS[frequency]

    frames_by_country = {}
    for file_name in file_names:
        code = extract_country_code(file_name)
        path = base_path / file_name
        df = aggregator(aggregate_categories(load_country(path)))
        frames_by_country[code] = df

    return frames_by_country


def merge_country_frames(
    frames_by_country: dict[str, pd.DataFrame],
) -> pd.DataFrame:
    """Prefix columns by country code and merge on the time index."""
    prefixed = []
    for code, df in frames_by_country.items():
        df_country = df.rename(columns={c: f"{code}_{c}" for c in df.columns})
        prefixed.append(df_country)

    merged = prefixed[0]
    for df_country in prefixed[1:]:
        merged = merged.merge(df_country, left_index=True, right_index=True, how="outer")

    return merged.sort_index()


def build_dataset(
    base_path: Path,
    scope: str = "top10",
    frequency: str = "monthly",
) -> pd.DataFrame:
    """Audit, select, load, aggregate, and merge country data."""
    audit_result = audit_csvs(base_path)
    selected_files = select_files(audit_result, scope=scope)
    frames_by_country = load_country_frames(selected_files, base_path, frequency=frequency)

    return merge_country_frames(frames_by_country)