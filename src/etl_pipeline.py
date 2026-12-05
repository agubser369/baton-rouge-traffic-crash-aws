"""
Baton Rouge Traffic Crash Analysis
AWS Cloud Data Engineering Project

Purpose:
Extract, transform, validate, and load traffic
crash records for downstream analysis in AWS Athena.
"""

import csv
import json
import math
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter


# Local project configuration
PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT
    / "Baton_Rouge_Traffic_Crash_Incidents_20261203.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "traffic_crashes_processed.csv"
)

METRICS_FILE = (
    PROJECT_ROOT
    / "results"
    / "etl_metrics.json"
)


# Columns containing binary indicators
BINARY_COLUMNS = [
    "injury",
    "fatality",
    "hit_and_run",
    "pedestrian_involved",
    "train_involved",
    "intersection"
]


def normalize_column_name(column):
    """Convert column names to snake_case."""
    return column.strip().lower().replace(" ", "_")


def normalize_date(value):
    """Convert source timestamps to ISO dates."""
    return datetime.strptime(
        value,
        "%Y %b %d %I:%M:%S %p"
    ).date().isoformat()


def transform_data(input_stream, output_stream):
    """Transform CSV records and return ETL metrics."""

    metrics = Counter({
        "source_records": 0,
        "processed_records": 0,
        "duplicates_removed": 0,
        "malformed_records": 0,
        "missing_incident_numbers": 0,
        "invalid_dates": 0,
        "invalid_binary_values": 0,
        "invalid_vehicle_counts": 0,
        "invalid_coordinates": 0
    })

    seen_rows = set()

    reader = csv.reader(input_stream)
    original_columns = next(reader)

    normalized_columns = [
        normalize_column_name(column)
        for column in original_columns
    ]

    # Exclude the nearly empty roadway condition column
    output_columns = [
        column for column in normalized_columns
        if column != "roadway_condition"
    ]

    writer = csv.DictWriter(
        output_stream,
        fieldnames=output_columns
    )

    writer.writeheader()

    for row in reader:

        metrics["source_records"] += 1

        # Validate row structure
        if len(row) != len(original_columns):
            metrics["malformed_records"] += 1
            continue

        # Remove exact duplicate source records
        row_key = tuple(row)

        if row_key in seen_rows:
            metrics["duplicates_removed"] += 1
            continue

        seen_rows.add(row_key)

        # Standardize columns and trim whitespace
        record = {
            column: value.strip()
            for column, value
            in zip(normalized_columns, row)
        }

        record.pop("roadway_condition", None)

        # Track missing incident identifiers
        if not record["incident_number"]:
            metrics["missing_incident_numbers"] += 1

        # Standardize crash dates
        try:
            record["crash_date"] = normalize_date(
                record["crash_date"]
            )
        except ValueError:
            record["crash_date"] = ""
            metrics["invalid_dates"] += 1

        # Validate binary indicators
        for column in BINARY_COLUMNS:

            value = record[column].strip().lower()

            if value in ("0", "false"):
                record[column] = 0

            elif value in ("1", "true"):
                record[column] = 1

            else:
                record[column] = ""
                metrics["invalid_binary_values"] += 1

        # Validate total vehicle counts
        try:
            vehicles = int(record["total_vehicles"])

            if vehicles < 0:
                raise ValueError

            record["total_vehicles"] = vehicles

        except ValueError:
            record["total_vehicles"] = ""
            metrics["invalid_vehicle_counts"] += 1

        # Validate geographic coordinates
        for column, minimum, maximum in [
            ("latitude", -90, 90),
            ("longitude", -180, 180)
        ]:

            try:
                coordinate = float(record[column])

                if not math.isfinite(coordinate):
                    raise ValueError

                if not minimum <= coordinate <= maximum:
                    raise ValueError

                # Preserve original coordinate precision

            except ValueError:
                record[column] = ""
                metrics["invalid_coordinates"] += 1

        # Write transformed record
        writer.writerow(record)
        metrics["processed_records"] += 1

    # Verify record reconciliation
    assert metrics["source_records"] == (
        metrics["processed_records"]
        + metrics["duplicates_removed"]
        + metrics["malformed_records"]
    )

    return {
        "execution_timestamp_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "source_columns": len(original_columns),
        "processed_columns": len(output_columns),
        **dict(metrics)
    }


def run_local_pipeline():
    """Execute the ETL pipeline locally."""

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with INPUT_FILE.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as source:

        with OUTPUT_FILE.open(
            "w",
            encoding="utf-8",
            newline=""
        ) as destination:

            metrics = transform_data(
                source,
                destination
            )

    with METRICS_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(metrics, file, indent=4)

    print("=" * 60)
    print("BATON ROUGE TRAFFIC CRASH ETL PIPELINE")
    print("=" * 60)

    print(json.dumps(metrics, indent=4))

    print("\nProcessed dataset:")
    print(OUTPUT_FILE)

    print("\nETL metrics:")
    print(METRICS_FILE)

    print("\nETL pipeline completed successfully.")


if __name__ == "__main__":
    run_local_pipeline()