import pandas as pd
from pathlib import Path


def load_dataset(file_path):
    """
    Load a CSV dataset and return a Pandas DataFrame.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    if path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported.")

    try:
        dataset = pd.read_csv(path)
    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file is empty.")

    if dataset.empty:
        raise ValueError("The dataset contains no records.")

    return dataset


def get_dataset_info(dataset):
    """
    Return basic information about the dataset.
    """

    return {
        "rows": dataset.shape[0],
        "columns": dataset.shape[1],
        "column_names": dataset.columns.tolist(),
        "data_types": dataset.dtypes.astype(str).to_dict()
    }