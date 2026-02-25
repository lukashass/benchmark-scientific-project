# SPDX-License-Identifier: MIT
# Copyright (c) 2024 Benchmark Author

"""Tests for climate_analyzer.loader."""

import textwrap
from pathlib import Path

import pandas as pd
import pytest

from climate_analyzer.loader import load_csv


def test_load_csv_returns_dataframe(tmp_path: Path) -> None:
    """load_csv should return a non-empty DataFrame."""
    csv_file = tmp_path / "test_climate.csv"
    csv_file.write_text(
        textwrap.dedent("""\
            year,month,avg_temp_c,precipitation_mm,co2_ppm
            2000,1,2.1,45.2,369.5
            2000,2,3.5,38.7,370.1
        """)
    )
    df = load_csv(csv_file)
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2


def test_load_csv_has_datetime_index(tmp_path: Path) -> None:
    """load_csv should set a DatetimeIndex named 'date'."""
    csv_file = tmp_path / "test_climate.csv"
    csv_file.write_text(
        textwrap.dedent("""\
            year,month,avg_temp_c,precipitation_mm,co2_ppm
            2000,1,2.1,45.2,369.5
        """)
    )
    df = load_csv(csv_file)
    assert isinstance(df.index, pd.DatetimeIndex)
    assert df.index.name == "date"


def test_load_csv_raises_file_not_found() -> None:
    """load_csv should raise FileNotFoundError for a missing file."""
    with pytest.raises(FileNotFoundError):
        load_csv("/nonexistent/path/data.csv")


def test_load_csv_raises_value_error_on_bad_csv(tmp_path: Path) -> None:
    """load_csv should raise ValueError when required columns are absent."""
    bad_csv = tmp_path / "bad.csv"
    bad_csv.write_text("col_a,col_b\n1,2\n")
    with pytest.raises(ValueError, match="missing required columns"):
        load_csv(bad_csv)
