# SPDX-License-Identifier: MIT
# Copyright (c) 2024 Benchmark Author

"""Statistical analysis functions for climate DataFrames."""

from __future__ import annotations

from typing import NamedTuple

import numpy as np
import pandas as pd
from scipy import stats


class TrendResult(NamedTuple):
    """Container for linear regression results."""

    slope: float
    intercept: float
    r_squared: float
    p_value: float
    std_err: float


def descriptive_stats(df: pd.DataFrame) -> dict[str, dict[str, float]]:
    """Compute mean, std, min, max, and median for each numeric column.

    Parameters
    ----------
    df:
        Climate DataFrame (expects numeric columns such as ``avg_temp_c``,
        ``precipitation_mm``, ``co2_ppm``).

    Returns
    -------
    dict[str, dict[str, float]]
        Mapping of column name → {mean, std, min, max, median}.
    """
    numeric = df.select_dtypes(include=[np.number])
    result: dict[str, dict[str, float]] = {}
    for col in numeric.columns:
        series = numeric[col].dropna()
        result[col] = {
            "mean": float(np.mean(series)),
            "std": float(np.std(series, ddof=1)),
            "min": float(np.min(series)),
            "max": float(np.max(series)),
            "median": float(np.median(series)),
        }
    return result


def rolling_average(
    df: pd.DataFrame, column: str, window: int = 12
) -> pd.Series:
    """Return the rolling mean of *column* with the given *window*.

    Parameters
    ----------
    df:
        Climate DataFrame.
    column:
        Name of the column to smooth.
    window:
        Rolling window size (default: 12 months).

    Returns
    -------
    pd.Series
        Rolling mean series aligned to the original index.

    Raises
    ------
    KeyError
        If *column* is not present in *df*.
    """
    if column not in df.columns:
        raise KeyError(f"Column '{column}' not found in DataFrame. Available: {list(df.columns)}")
    return df[column].rolling(window=window, min_periods=1).mean()


def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Return the Pearson correlation matrix for all numeric columns.

    Parameters
    ----------
    df:
        Climate DataFrame.

    Returns
    -------
    pd.DataFrame
        Symmetric correlation matrix.
    """
    numeric = df.select_dtypes(include=[np.number])
    return numeric.corr(method="pearson")


def linear_trend(df: pd.DataFrame, column: str) -> TrendResult:
    """Fit a linear trend to *column* using OLS regression.

    The independent variable is an integer index (0, 1, 2, …) representing
    equally-spaced time steps (months).

    Parameters
    ----------
    df:
        Climate DataFrame with a DatetimeIndex.
    column:
        Numeric column to regress.

    Returns
    -------
    TrendResult
        Named tuple with slope, intercept, r_squared, p_value, std_err.

    Raises
    ------
    KeyError
        If *column* is not present in *df*.
    """
    if column not in df.columns:
        raise KeyError(f"Column '{column}' not found. Available: {list(df.columns)}")

    series = df[column].dropna()
    x = np.arange(len(series), dtype=float)
    result = stats.linregress(x, series.values)

    return TrendResult(
        slope=float(result.slope),
        intercept=float(result.intercept),
        r_squared=float(result.rvalue ** 2),
        p_value=float(result.pvalue),
        std_err=float(result.stderr),
    )
