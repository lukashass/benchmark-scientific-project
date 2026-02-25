# SPDX-License-Identifier: MIT
# Copyright (c) 2024 Benchmark Author

"""Tests for climate_analyzer.plots."""

from pathlib import Path

import pytest

from climate_analyzer.plots import (
    plot_co2_trend,
    plot_correlation_heatmap,
    plot_temperature_trend,
)
from climate_analyzer.stats import (
    correlation_matrix,
    linear_trend,
    rolling_average,
)


def test_plot_temperature_trend_creates_file(sample_df, tmp_path: Path) -> None:
    """plot_temperature_trend should create a non-empty PNG file."""
    rolling = rolling_average(sample_df, "avg_temp_c", window=3)
    out = tmp_path / "temp_trend.png"
    result = plot_temperature_trend(sample_df, rolling, out)
    assert result.exists()
    assert result.stat().st_size > 0


def test_plot_correlation_heatmap_creates_file(sample_df, tmp_path: Path) -> None:
    """plot_correlation_heatmap should create a non-empty PNG file."""
    corr = correlation_matrix(sample_df)
    out = tmp_path / "heatmap.png"
    result = plot_correlation_heatmap(corr, out)
    assert result.exists()
    assert result.stat().st_size > 0


def test_plot_co2_trend_creates_file(sample_df, tmp_path: Path) -> None:
    """plot_co2_trend should create a non-empty PNG file."""
    trend = linear_trend(sample_df, "co2_ppm")
    out = tmp_path / "co2_trend.png"
    result = plot_co2_trend(sample_df, trend, out)
    assert result.exists()
    assert result.stat().st_size > 0
