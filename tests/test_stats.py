# SPDX-License-Identifier: MIT
# Copyright (c) 2024 Benchmark Author

"""Tests for climate_analyzer.stats."""

import numpy as np
import pytest

from climate_analyzer.stats import (
    correlation_matrix,
    descriptive_stats,
    linear_trend,
    rolling_average,
)


def test_descriptive_stats_keys(sample_df):
    """descriptive_stats should return keys for each numeric column."""
    result = descriptive_stats(sample_df)
    assert "avg_temp_c" in result
    assert "precipitation_mm" in result
    assert "co2_ppm" in result


def test_descriptive_stats_values(sample_df):
    """Each stat dict should contain mean, std, min, max, median."""
    result = descriptive_stats(sample_df)
    for col_stats in result.values():
        assert set(col_stats.keys()) == {"mean", "std", "min", "max", "median"}


def test_descriptive_stats_mean_reasonable(sample_df):
    """The mean temperature should be within the range of the data."""
    result = descriptive_stats(sample_df)
    mean_temp = result["avg_temp_c"]["mean"]
    assert 0 < mean_temp < 30


def test_rolling_average_length(sample_df):
    """rolling_average should return a Series of the same length as the input."""
    rolling = rolling_average(sample_df, "avg_temp_c", window=3)
    assert len(rolling) == len(sample_df)


def test_rolling_average_missing_column_raises(sample_df):
    """rolling_average should raise KeyError for an unknown column."""
    with pytest.raises(KeyError):
        rolling_average(sample_df, "nonexistent_col")


def test_linear_trend_co2_slope_positive(sample_df):
    """CO₂ OLS slope should be positive (rising concentration)."""
    trend = linear_trend(sample_df, "co2_ppm")
    assert trend.slope > 0


def test_linear_trend_r_squared_range(sample_df):
    """R² should be between 0 and 1 inclusive."""
    trend = linear_trend(sample_df, "co2_ppm")
    assert 0.0 <= trend.r_squared <= 1.0


def test_correlation_matrix_symmetry(sample_df):
    """The Pearson correlation matrix should be symmetric."""
    corr = correlation_matrix(sample_df)
    np.testing.assert_allclose(corr.values, corr.values.T, atol=1e-10)


def test_correlation_matrix_diagonal_ones(sample_df):
    """Diagonal entries of the correlation matrix should be 1."""
    corr = correlation_matrix(sample_df)
    np.testing.assert_allclose(np.diag(corr.values), 1.0, atol=1e-10)
