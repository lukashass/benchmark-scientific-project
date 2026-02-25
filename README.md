# climate-analyzer

A CLI tool for loading, statistically analysing, and visualising historical climate CSV data
(temperature, precipitation, CO₂).

## Features

- Load climate CSV data with automatic validation and DatetimeIndex construction
- Compute descriptive statistics (mean, std, min, max, median) per variable
- Calculate rolling averages and Pearson correlation matrices
- Fit OLS linear trends via SciPy
- Generate publication-quality plots with Matplotlib and Seaborn
- Fetch remote CSV datasets over HTTP with `requests`

## Installation

```bash
pip install -e ".[dev]"
```

## Usage

```bash
# Analyse bundled data with plots saved to results/
climate-analyzer --input data/climate_data.csv --output results/

# Statistics only (no plots)
climate-analyzer --input data/climate_data.csv --no-plots
```

## Running Tests

```bash
pytest tests/ -v
```

## Project Structure

```
benchmark-scientific-project/
├── pyproject.toml
├── LICENSE
├── README.md
├── MANIFEST.in
├── data/
│   └── climate_data.csv       # 660 rows, 1970-01 to 2024-12
├── src/
│   └── climate_analyzer/
│       ├── __init__.py
│       ├── loader.py           # CSV loading + requests fetch
│       ├── stats.py            # numpy/scipy statistics
│       ├── plots.py            # matplotlib/seaborn plots
│       └── cli.py              # argparse CLI entry point
└── tests/
    ├── conftest.py
    ├── test_loader.py
    ├── test_stats.py
    └── test_plots.py
```

## Dependencies

| Package    | License      | Purpose                        |
|------------|--------------|-------------------------------|
| numpy      | BSD-3-Clause | Array math                     |
| pandas     | BSD-3-Clause | DataFrame loading/manipulation |
| matplotlib | PSF-2.0+BSD  | Plotting (multi-license)       |
| scipy      | BSD-3-Clause | Linear regression, stats       |
| seaborn    | BSD-3-Clause | Correlation heatmap            |
| requests   | Apache-2.0   | Remote CSV fetch               |
| pytest     | MIT (dev)    | Test runner                    |

## License

MIT — see [LICENSE](LICENSE).
