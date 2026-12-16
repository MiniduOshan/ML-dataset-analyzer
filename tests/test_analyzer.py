import pandas as pd

from src.analyzer import (
    analyze_dataset,
    detect_missing_values,
    detect_duplicate_rows,
    generate_quality_report
)


def create_sample_dataset():
    return pd.DataFrame({
        "age": [20, 30, 40, 30],
        "salary": [30000, 50000, None, 50000]
    })


def test_analyze_dataset():
    dataset = create_sample_dataset()

    result = analyze_dataset(dataset)

    assert result["age"]["mean"] == 30.0
    assert result["age"]["median"] == 30.0


def test_detect_missing_values():
    dataset = create_sample_dataset()

    result = detect_missing_values(dataset)

    assert result["salary"]["missing_count"] == 1


def test_detect_duplicate_rows():
    dataset = create_sample_dataset()

    assert detect_duplicate_rows(dataset) == 1


def test_generate_quality_report():
    dataset = create_sample_dataset()

    result = generate_quality_report(dataset)

    assert result["total_rows"] == 4
    assert result["total_columns"] == 2
    assert result["total_missing_values"] == 1
    assert result["duplicate_rows"] == 1