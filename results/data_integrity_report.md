# Data Integrity Validation Report

## Objective

Verify that the local Python ETL pipeline and the AWS Lambda
ETL pipeline produce identical processed datasets when
executed against the same source data.

## Validation Methodology

SHA-256 cryptographic hashing was used to independently
compare the locally generated CSV file with the processed
CSV file downloaded from Amazon S3.

The following command was executed from the project root:

```bash
shasum -a 256 results/traffic_crashes_processed.csv traffic_crashes_processed.csv
```

## SHA-256 Results

| Execution Environment | SHA-256 Hash |
|---|---|
| Local Python | `7294ba173d0fa7ba278e0a9b3dd1c87b138b69f769b60ba260a3325d94337c9f` |
| AWS Lambda | `7294ba173d0fa7ba278e0a9b3dd1c87b138b69f769b60ba260a3325d94337c9f` |

**Validation Status: PASSED**

## Data Quality Reconciliation

| Metric | Local Python | AWS Lambda |
|---|---:|---:|
| Source records | 65,527 | 65,527 |
| Processed records | 64,753 | 64,753 |
| Source columns | 29 | 29 |
| Processed columns | 28 | 28 |
| Duplicates removed | 774 | 774 |
| Malformed records | 0 | 0 |
| Missing incident numbers | 15 | 15 |
| Invalid dates | 0 | 0 |
| Invalid binary values | 0 | 0 |
| Invalid vehicle counts | 0 | 0 |
| Invalid coordinates | 0 | 0 |

All 11 ETL metrics matched across both execution environments.

## Validation Summary

- SHA-256 hash comparison: PASSED
- Record count reconciliation: PASSED
- Column count reconciliation: PASSED
- Data quality metric reconciliation: PASSED
- Cross-environment reproducibility: PASSED
- Git dataset exclusion: PASSED

## Conclusion

The matching SHA-256 hashes provide strong evidence that
the local Python and AWS Lambda ETL pipelines generated
byte-for-byte equivalent datasets.

These results demonstrate reproducible data transformation,
data integrity, and successful migration of existing Python
ETL logic to a serverless AWS environment.

Validation performed on December 5, 2026.

## Limitations

Validation was performed against a single source dataset
and one successful AWS Lambda execution. Matching outputs
demonstrate consistency across the tested environments,
but do not independently establish the accuracy of the
original source data.

Both CSV files are excluded from the public GitHub
repository through the project's .gitignore configuration.
