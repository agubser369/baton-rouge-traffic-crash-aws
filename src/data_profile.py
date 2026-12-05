"""
Baton Rouge Traffic Crash Analysis
AWS Cloud Data Engineering Project

Purpose:
Profile the raw CSV dataset before developing
the AWS Lambda ETL pipeline.
"""

import csv
from pathlib import Path
from collections import Counter


# Define the source dataset path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "Baton_Rouge_Traffic_Crash_Incidents_20261203.csv"
)


def profile_dataset():

    total_records = 0
    duplicate_records = 0
    malformed_records = 0
    missing_values = Counter()
    unique_rows = set()

    with DATA_FILE.open(
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.reader(file)
        columns = next(reader)

        for row in reader:

            total_records += 1

            # Identify malformed records
            if len(row) != len(columns):
                malformed_records += 1
                continue

            # Identify exact duplicate records
            row_key = tuple(row)

            if row_key in unique_rows:
                duplicate_records += 1
            else:
                unique_rows.add(row_key)

            # Identify missing values
            for column, value in zip(columns, row):
                if not value.strip():
                    missing_values[column] += 1

    # Display profiling results
    print("=" * 60)
    print("BATON ROUGE TRAFFIC CRASH DATA PROFILE")
    print("=" * 60)

    print(f"\nSource file: {DATA_FILE.name}")
    print(f"Total records: {total_records:,}")
    print(f"Total columns: {len(columns)}")
    print(f"Duplicate records: {duplicate_records:,}")
    print(f"Malformed records: {malformed_records:,}")

    print("\nCOLUMN NAMES")
    print("-" * 60)

    for index, column in enumerate(columns, start=1):
        print(f"{index}. {column}")

    print("\nMISSING VALUES BY COLUMN")
    print("-" * 60)

    valid_records = total_records - malformed_records

    for column in columns:

        count = missing_values[column]

        percentage = (
            count / valid_records * 100
            if valid_records else 0
        )

        print(f"{column}: {count:,} ({percentage:.2f}%)")

    print("\nData profiling completed successfully.")


if __name__ == "__main__":
    profile_dataset()