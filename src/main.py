import argparse

from src.loader import load_dataset, get_dataset_info
from src.analyzer import (
    analyze_dataset,
    generate_quality_report
)


def display_report(dataset):
    info = get_dataset_info(dataset)
    statistics = analyze_dataset(dataset)
    quality = generate_quality_report(dataset)

    print("\n" + "=" * 50)
    print("          ML DATASET ANALYZER")
    print("=" * 50)

    print("\nDATASET INFORMATION")
    print("-" * 50)

    print(f"Total rows: {info['rows']}")
    print(f"Total columns: {info['columns']}")
    print(f"Columns: {', '.join(info['column_names'])}")

    print("\nSTATISTICAL ANALYSIS")
    print("-" * 50)

    if not statistics:
        print("No numerical columns found.")
    else:
        for column, values in statistics.items():
            print(f"\nColumn: {column}")

            for metric, value in values.items():
                print(f"  {metric}: {value}")

    print("\nDATA QUALITY REPORT")
    print("-" * 50)

    print(f"Missing values: {quality['total_missing_values']}")
    print(f"Duplicate rows: {quality['duplicate_rows']}")

    for column, values in quality["missing_values"].items():
        print(
            f"{column}: {values['missing_count']} missing "
            f"({values['missing_percentage']}%)"
        )

    print("\n" + "=" * 50)


def main():
    parser = argparse.ArgumentParser(
        description="Analyze CSV datasets."
    )

    parser.add_argument(
        "file",
        help="Path to the CSV dataset"
    )

    args = parser.parse_args()

    try:
        dataset = load_dataset(args.file)
        display_report(dataset)

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()