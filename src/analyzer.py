import pandas as pd
import numpy as np


def analyze_dataset(dataset):
    """
    Generate statistical analysis for numerical columns.
    """

    numerical_data = dataset.select_dtypes(include=np.number)

    if numerical_data.empty:
        return {}

    analysis = {}

    for column in numerical_data.columns:
        values = numerical_data[column].dropna()

        if values.empty:
            continue

        analysis[column] = {
            "mean": round(float(values.mean()), 2),
            "median": round(float(values.median()), 2),
            "mode": values.mode().tolist(),
            "standard_deviation": round(float(values.std()), 2),
            "minimum": float(values.min()),
            "maximum": float(values.max())
        }

    return analysis


def get_descriptive_statistics(dataset):
    """
    Return Pandas descriptive statistics.
    """

    return dataset.describe(include="all").fillna("").to_dict()