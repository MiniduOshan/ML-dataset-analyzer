import pandas as pd
import pytest

from src.loader import load_dataset, get_dataset_info


def test_load_dataset(tmp_path):
    file_path = tmp_path / "sample.csv"
    file_path.write_text("name,age\nJohn,25\nSarah,30")

    dataset = load_dataset(file_path)

    assert len(dataset) == 2
    assert list(dataset.columns) == ["name", "age"]


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_dataset("missing.csv")


def test_get_dataset_info():
    dataset = pd.DataFrame({
        "name": ["John", "Sarah"],
        "age": [25, 30]
    })

    info = get_dataset_info(dataset)

    assert info["rows"] == 2
    assert info["columns"] == 2