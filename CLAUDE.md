# CLAUDE.md — climate-analyzer benchmark project

## Package management
- **Always use `poetry`** — never `pip` or `uv` directly
- Install: `poetry install`
- Run tools: `poetry run pytest`, `poetry run climate-analyzer`

## Project purpose
Benchmark dataset for the open-source review toolkit / ScanCode license scanning pipeline.
Not intended for production use — designed to exercise ScanCode's full detection ruleset.

## Key commands
```bash
poetry install                                               # install all deps (incl. dev)
poetry run pytest tests/ -v                                  # run tests (16 tests, all pass)
poetry run climate-analyzer --input data/climate_data.csv --output results/   # CLI end-to-end
scancode --license --copyright --json-pp results/scancode_source.json src/ pyproject.toml LICENSE
scancode --license --copyright --package --json-pp results/scancode_full.json .
```

## Architecture
- `src/climate_analyzer/loader.py` — CSV load + remote fetch via requests
- `src/climate_analyzer/stats.py`  — numpy/scipy descriptive stats, rolling avg, OLS trend
- `src/climate_analyzer/plots.py`  — matplotlib + seaborn plots (saved to PNG, Agg backend)
- `src/climate_analyzer/cli.py`    — argparse CLI entry point (`climate-analyzer`)
- `data/climate_data.csv`          — 660 rows, 1970-01 → 2024-12, generated with seed 42
- `tests/conftest.py`              — `sample_df` fixture (6-row in-memory DataFrame)

## ScanCode anchors
- `LICENSE` — verbatim MIT text → `is_license_text: true`
- Every `.py` file has `# SPDX-License-Identifier: MIT` header
- `pyproject.toml` has `license = "MIT"` + MIT classifier

## Dependency licenses (for ScanCode verification)
numpy/pandas/scipy/seaborn → BSD-3-Clause, matplotlib → PSF+BSD, requests → Apache-2.0, pytest → MIT
