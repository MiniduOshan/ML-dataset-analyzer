# ML-dataset-analyzer
# ML Dataset Analyzer

A Python-based tool for analyzing CSV datasets and identifying data-quality issues. This project provides statistical summaries, missing-value detection, and duplicate-row analysis through a simple command-line interface.

## Features

- Load CSV datasets using Pandas.
- Display dataset dimensions and column information.
- Calculate mean, median, mode, standard deviation, minimum, and maximum.
- Detect missing values and calculate missing-value percentages.
- Identify duplicate rows.
- Generate a dataset quality report.
- Run automated tests using Pytest.

## Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/MiniduOshan/ml-dataset-analyzer.git
cd ml-dataset-analyzer
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the analyzer with a CSV file:

```bash
python -m src.main data/sample.csv
```

## Run Tests

```bash
python -m pytest -v
```

## Project Structure

```text
ml-dataset-analyzer/
├── data/
├── src/
│   ├── loader.py
│   ├── analyzer.py
│   └── main.py
├── tests/
│   ├── test_loader.py
│   └── test_analyzer.py
├── requirements.txt
└── README.md
```

## Project Status

Day 1 – Initial implementation completed.

## Future Improvements

- Data visualization and correlation heatmaps.
- Export analysis reports to CSV and PDF.
- Support for larger datasets.
- Interactive web dashboard.
- Automated data-quality recommendations.

## Author

**Minidu Oshan**

GitHub: [@MiniduOshan](https://github.com/MiniduOshan)