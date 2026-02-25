# SPDX-License-Identifier: MIT
# Copyright (c) 2024 Benchmark Author

"""Shared pytest fixtures for climate-analyzer tests."""

import pandas as pd
import pytest

from climate_analyzer.loader import _build_datetime_index


@pytest.fixture
def sample_df() -> pd.DataFrame:
    """Return a minimal 6-row climate DataFrame (2000-01 to 2001-06)."""
    raw = pd.DataFrame(
        {
            "year":  [2000, 2000, 2000, 2001, 2001, 2001],
            "month": [   1,    2,    3,    4,    5,    6],
            "avg_temp_c":       [ 2.1,  3.5,  8.2, 13.7, 18.4, 22.1],
            "precipitation_mm": [45.2, 38.7, 52.3, 41.8, 60.1, 35.9],
            "co2_ppm":          [369.5, 370.1, 370.8, 371.4, 372.0, 372.7],
        }
    )
    return _build_datetime_index(raw)
