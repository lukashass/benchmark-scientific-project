# SPDX-License-Identifier: MIT
# Copyright (c) 2024 Benchmark Author

"""CSV loading and remote fetch utilities for climate data."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import requests

REQUIRED_COLUMNS = {"year", "month", "avg_temp_c", "precipitation_mm", "co2_ppm"}


def load_csv(path: str | Path) -> pd.DataFrame:
    """Load a climate CSV file and return a DataFrame with a DatetimeIndex.

    Parameters
    ----------
    path:
        Path to the CSV file.

    Returns
    -------
    pd.DataFrame
        DataFrame indexed by a monthly DatetimeIndex (``date`` column).

    Raises
    ------
    FileNotFoundError
        If *path* does not exist.
    ValueError
        If required columns are missing from the CSV.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Climate data file not found: {path}")

    df = pd.read_csv(path)
    _validate_columns(df)
    df = _build_datetime_index(df)
    return df


def fetch_remote_csv(url: str, timeout: int = 30) -> pd.DataFrame:
    """Fetch a climate CSV from a remote URL and return a processed DataFrame.

    Parameters
    ----------
    url:
        HTTP(S) URL pointing to a CSV resource.
    timeout:
        Request timeout in seconds.

    Returns
    -------
    pd.DataFrame
        Processed DataFrame with a DatetimeIndex.

    Raises
    ------
    requests.HTTPError
        If the server returns a non-2xx status code.
    ValueError
        If required columns are missing from the downloaded CSV.
    """
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()

    from io import StringIO

    df = pd.read_csv(StringIO(response.text))
    _validate_columns(df)
    df = _build_datetime_index(df)
    return df


def _validate_columns(df: pd.DataFrame) -> None:
    """Raise ValueError if *df* is missing any required columns."""
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(
            f"CSV is missing required columns: {sorted(missing)}. "
            f"Found: {sorted(df.columns.tolist())}"
        )


def _build_datetime_index(df: pd.DataFrame) -> pd.DataFrame:
    """Create a ``date`` column from *year* and *month* and set it as the index."""
    df = df.copy()
    df["date"] = pd.to_datetime(
        df["year"].astype(str) + "-" + df["month"].astype(str).str.zfill(2),
        format="%Y-%m",
    )
    df = df.set_index("date")
    return df
