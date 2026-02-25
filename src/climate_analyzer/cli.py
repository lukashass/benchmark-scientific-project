# SPDX-License-Identifier: MIT
# Copyright (c) 2024 Benchmark Author

"""Command-line interface for climate-analyzer."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .loader import load_csv
from .stats import correlation_matrix, descriptive_stats, linear_trend, rolling_average
from .plots import plot_co2_trend, plot_correlation_heatmap, plot_temperature_trend


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="climate-analyzer",
        description="Load, analyse, and visualise historical climate CSV data.",
    )
    parser.add_argument(
        "--input",
        metavar="PATH",
        required=True,
        help="Path to the climate CSV file.",
    )
    parser.add_argument(
        "--output",
        metavar="DIR",
        default="results",
        help="Directory for output plots and reports (default: results/).",
    )
    parser.add_argument(
        "--no-plots",
        action="store_true",
        help="Skip plot generation (statistics only).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Entry point for the climate-analyzer CLI.

    Returns
    -------
    int
        Exit code (0 = success, 1 = error).
    """
    parser = _build_parser()
    args = parser.parse_args(argv)

    # --- Load data ---
    try:
        df = load_csv(args.input)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR loading data: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # --- Descriptive statistics ---
    desc = descriptive_stats(df)
    print("\n=== Descriptive Statistics ===")
    for col, vals in desc.items():
        print(f"\n  {col}:")
        for stat_name, value in vals.items():
            print(f"    {stat_name:8s}: {value:.4f}")

    # --- CO₂ linear trend ---
    co2_trend = linear_trend(df, "co2_ppm")
    print("\n=== CO₂ Linear Trend (OLS) ===")
    print(f"  slope     : {co2_trend.slope:.6f} ppm/month")
    print(f"  intercept : {co2_trend.intercept:.4f} ppm")
    print(f"  R²        : {co2_trend.r_squared:.6f}")
    print(f"  p-value   : {co2_trend.p_value:.2e}")

    # --- Correlation matrix ---
    corr = correlation_matrix(df)
    print("\n=== Pearson Correlation Matrix ===")
    print(corr.to_string())

    # --- Plots ---
    if not args.no_plots:
        rolling = rolling_average(df, "avg_temp_c", window=12)

        temp_plot = plot_temperature_trend(df, rolling, output_dir / "temperature_trend.png")
        print(f"\nSaved temperature trend plot → {temp_plot}")

        heatmap = plot_correlation_heatmap(corr, output_dir / "correlation_heatmap.png")
        print(f"Saved correlation heatmap    → {heatmap}")

        co2_plot = plot_co2_trend(df, co2_trend, output_dir / "co2_trend.png")
        print(f"Saved CO₂ trend plot         → {co2_plot}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
