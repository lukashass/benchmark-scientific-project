# SPDX-License-Identifier: MIT
# Copyright (c) 2024 Benchmark Author

"""Plotting functions for climate analysis results."""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # non-interactive backend for file output

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from .stats import TrendResult


def plot_temperature_trend(
    df: pd.DataFrame,
    rolling: pd.Series,
    output_path: str | Path,
) -> Path:
    """Plot monthly temperature as a line and overlay its rolling average.

    Parameters
    ----------
    df:
        Climate DataFrame with ``avg_temp_c`` column and a DatetimeIndex.
    rolling:
        Pre-computed rolling average series (same index as *df*).
    output_path:
        Destination file path for the PNG image.

    Returns
    -------
    Path
        Resolved path to the saved PNG file.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df.index, df["avg_temp_c"], alpha=0.4, linewidth=0.8, label="Monthly mean")
    ax.plot(rolling.index, rolling, linewidth=2, color="tab:red", label="12-month rolling avg")
    ax.set_title("Global Average Temperature Trend (1970–2024)")
    ax.set_xlabel("Date")
    ax.set_ylabel("Temperature (°C)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path.resolve()


def plot_correlation_heatmap(
    corr_matrix: pd.DataFrame,
    output_path: str | Path,
) -> Path:
    """Render an annotated Seaborn correlation heatmap.

    Parameters
    ----------
    corr_matrix:
        Square Pearson correlation DataFrame (from :func:`~stats.correlation_matrix`).
    output_path:
        Destination file path for the PNG image.

    Returns
    -------
    Path
        Resolved path to the saved PNG file.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(7, 6))
    sns.heatmap(
        corr_matrix,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        square=True,
        ax=ax,
    )
    ax.set_title("Climate Variable Correlation Matrix")
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path.resolve()


def plot_co2_trend(
    df: pd.DataFrame,
    trend: TrendResult,
    output_path: str | Path,
) -> Path:
    """Plot CO₂ concentration as a scatter plot with an OLS trend line.

    Parameters
    ----------
    df:
        Climate DataFrame with ``co2_ppm`` column and a DatetimeIndex.
    trend:
        Linear regression result from :func:`~stats.linear_trend`.
    output_path:
        Destination file path for the PNG image.

    Returns
    -------
    Path
        Resolved path to the saved PNG file.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    x = np.arange(len(df), dtype=float)
    y_fit = trend.intercept + trend.slope * x

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.scatter(df.index, df["co2_ppm"], s=5, alpha=0.6, label="Monthly CO₂")
    ax.plot(
        df.index,
        y_fit,
        color="tab:orange",
        linewidth=2,
        label=f"OLS trend (slope={trend.slope:.4f} ppm/month)",
    )
    ax.set_title("Atmospheric CO₂ Concentration Trend (1970–2024)")
    ax.set_xlabel("Date")
    ax.set_ylabel("CO₂ (ppm)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path.resolve()
