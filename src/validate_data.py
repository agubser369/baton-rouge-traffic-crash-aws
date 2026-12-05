
"""
Baton Rouge Traffic Crash Analysis
AWS Cloud Data Engineering Project

Purpose:
Independently validate the processed dataset
and verify ETL data quality requirements.
"""

import csv
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "traffic_crashes_processed.csv"
)

BINARY_COLUMNS = [
    "injury",
    "fatality",
    "hit_and_run",
    "pedestrian_involved",
    "train_involved",
    "intersection"
]


def validate_data():

    with INPUT_FILE.open(
        "r",
        encoding="utf-8",
        newline=""
    ) as file:

        reader = csv.DictReader(file)
        columns = reader.fieldnames
        rows = list(reader)

    print("=" * 60)
    print("INDEPENDENT PROCESSED DATA VALIDATION")
    print("=" * 60)

    print(f"Total records: {len(rows):,}")
    print(f"Total columns: {len(columns)}")

    missing_ids = sum(
        not row["incident_number"]
        for row in rows
    )

    unique_ids = len({
        row["incident_number"]
        for row in rows
        if row["incident_number"]
    })

    print(f"Missing incident numbers: {missing_ids:,}")
    print(f"Unique nonblank incident numbers: {unique_ids:,}")

    print("\nBINARY COLUMN DISTRIBUTIONS")

    total_invalid = 0

    for column in BINARY_COLUMNS:

        counts = Counter(
            row[column] for row in rows
        )

        invalid = sum(
            count
            for value, count in counts.items()
            if value not in ("0", "1")
        )

        total_invalid += invalid

        print(f"\n{column}:")
        print(f"  0: {counts['0']:,}")
        print(f"  1: {counts['1']:,}")
        print(f"  Invalid: {invalid:,}")

    roadway_present = "roadway_condition" in columns

    print("\nRoadway condition column present:",
          roadway_present)

    checks = {
        "Record count": len(rows) == 64753,
        "Column count": len(columns) == 28,
        "Missing incident numbers": missing_ids == 15,
        "Unique incident numbers": unique_ids == 64443,
        "Binary values": total_invalid == 0,
        "Schema validation": not roadway_present
    }

    print("\nVALIDATION RESULTS")
    print("-" * 60)

    for check, passed in checks.items():

        status = "PASS" if passed else "FAIL"

        print(f"{check}: {status}")

    if all(checks.values()):

        print("\nAll validation checks passed.")

    else:

        print("\nOne or more validation checks failed.")
        raise SystemExit(1)


if __name__ == "__main__":
    validate_data()
