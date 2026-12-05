# Baton Rouge Traffic Crash Analysis — AWS Cloud Data Engineering

## Project Overview

This project develops a serverless cloud-based ETL pipeline
using public traffic crash data from Baton Rouge, Louisiana.

The project demonstrates data ingestion, transformation,
validation, cloud storage, infrastructure configuration,
and SQL-based analysis using Amazon Web Services (AWS).

Python transformation logic was developed and validated
locally before being deployed to AWS Lambda. Independent
SHA-256 hash comparisons confirmed that the local and
cloud-generated datasets were byte-for-byte equivalent.

## Project Objectives

- Develop a reproducible serverless ETL pipeline using Python.
- Store raw and processed datasets in Amazon S3.
- Transform and validate data using AWS Lambda.
- Catalog structured data using AWS Glue Data Catalog.
- Execute analytical SQL queries using Amazon Athena.
- Implement least-privilege access using AWS IAM.
- Monitor pipeline execution using Amazon CloudWatch.
- Validate data integrity across local and cloud environments.
- Maintain source code and documentation using Git and GitHub.

## Technologies

| Technology | Application |
|---|---|
| Python 3.13 | ETL development and data validation |
| Boto3 | AWS SDK integration |
| Amazon S3 | Raw and processed data storage |
| AWS Lambda | Serverless ETL execution |
| AWS IAM | Resource access and security |
| Amazon CloudWatch | Execution logging and monitoring |
| SHA-256 | Independent data integrity validation |
| AWS Glue Data Catalog | Data cataloging (planned) |
| Amazon Athena | Serverless SQL analysis (planned) |
| SQL | Analytical queries (planned) |
| Git and GitHub | Version control and documentation |
| Visual Studio Code | Development environment |

## Cloud Architecture

```mermaid
flowchart TD
    A["Public Traffic<br/>Crash Dataset"] --> B["Amazon S3<br/>Raw Data"]
    B --> C["AWS Lambda<br/>Python ETL"]
    C --> D["Amazon S3<br/>Processed Data"]
    E["AWS IAM<br/>Execution Role"] --> C
    C --> F["Amazon<br/>CloudWatch"]
    D -.-> G["AWS Glue<br/>Data Catalog"]
    G -.-> H["Amazon Athena"]
    D -.-> H
    H -.-> I["Amazon S3<br/>Query Results"]
```

Solid arrows represent implemented components.
Dashed arrows represent planned components.

## Dataset Overview

**Dataset:** Baton Rouge Traffic Crash Incidents

**Source file:** Baton_Rouge_Traffic_Crash_Incidents_20261203.csv

| Dataset characteristic | Value |
|---|---:|
| Original records | 65,527 |
| Original columns | 29 |
| Original file size | Approximately 23.6 MiB |
| Exact duplicate records | 774 |
| Processed records | 64,753 |
| Processed columns | 28 |
| Processed file size | Approximately 18.9 MiB |

The dataset contains traffic crash incident identifiers,
dates, locations, roadway characteristics, environmental
conditions, injury and fatality indicators, vehicle counts,
and geographic coordinates.

## ETL Pipeline

### Extract

- Retrieve the original CSV dataset from Amazon S3.
- Inspect the source schema and record structure.
- Identify missing values and duplicate records.

### Transform

- Normalize column names to snake_case.
- Remove exact duplicate records.
- Remove the nearly empty roadway_condition column.
- Standardize crash dates to ISO date format.
- Normalize binary indicators to 0 and 1.
- Validate vehicle counts and geographic coordinates.
- Preserve and report records with missing incident numbers.
- Reconcile source and processed record counts.

### Load

- Write the transformed CSV dataset to Amazon S3.
- Record execution and data quality metrics.
- Generate operational logs using Amazon CloudWatch.

The same Python transformation function is shared by the
local ETL pipeline and the AWS Lambda handler.

## Data Quality Results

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

Approximately 98.82% of source records were retained after
duplicate removal, and the dataset's storage footprint
was reduced by approximately 20%.

## AWS Lambda Execution Performance

The first cloud-based ETL execution was successfully
completed on December 5, 2026.

| Performance metric | Result |
|---|---:|
| AWS region | us-east-2 |
| Execution status | Successful |
| HTTP status code returned by handler | 200 |
| Execution duration | 6,485.20 ms |
| Billed duration | 6,821 ms |
| Initialization duration | 335.41 ms |
| Allocated memory | 1,024 MB |
| Maximum memory used | 338 MB |
| Memory utilization | 33.01% |
| Configured timeout | 60 seconds |

The pipeline processed 65,527 source records in
approximately 6.49 seconds during the observed execution.

Detailed results are available in
[aws_etl_metrics.json](results/aws_etl_metrics.json).

## Data Integrity Validation

SHA-256 cryptographic hashing was used to independently
compare the locally generated CSV dataset with the
AWS Lambda-generated dataset downloaded from Amazon S3.

Both files produced the following SHA-256 hash:

```text
7294ba173d0fa7ba278e0a9b3dd1c87b138b69f769b60ba260a3325d94337c9f
```

**Validation Status: PASSED**

The matching hashes provide strong evidence of byte-for-byte
equivalence and demonstrate reproducible data transformation
across the tested local and cloud environments.

See the complete
[Data Integrity Validation Report](results/data_integrity_report.md).

## Security and Cost Management

The project was designed to minimize unnecessary cloud
resource consumption while demonstrating secure AWS
infrastructure configuration.

### Security

- Least-privilege IAM execution role.
- S3 read access restricted to the raw data prefix.
- S3 write access restricted to the processed data prefix.
- S3 Block Public Access enabled.
- Server-side encryption using SSE-S3.
- Environment variables used for resource configuration.
- No hardcoded AWS credentials in source code.
- Local datasets and credentials excluded from Git.

### Cost Management

- AWS Free plan used for project development.
- Manual Lambda invocation rather than automatic triggers.
- No provisioned concurrency.
- No additional VPC infrastructure.
- Seven-day CloudWatch log retention.
- S3 versioning disabled to avoid accumulating object versions.
- Small, source-only Lambda deployment package.

Actual AWS usage and applicable free allowances or credits
depend on account configuration and resource consumption.

## Repository Structure

```text
baton-rouge-traffic-crash-aws/
├── architecture/
├── infrastructure/
├── results/
│   ├── aws_etl_metrics.json
│   ├── data_integrity_report.md
│   └── etl_metrics.json
├── sql/
├── src/
│   ├── data_profile.py
│   ├── etl_pipeline.py
│   ├── lambda_function.py
│   └── validate_data.py
├── .gitignore
├── README.md
└── requirements.txt
```

The architecture, infrastructure, and SQL directories are
reserved for additional project documentation and analytical
components.

Raw datasets, processed CSV files, virtual environments,
credentials, and generated deployment packages are excluded
from the public repository.

## Local Reproduction Instructions

Clone the repository:

```bash
git clone https://github.com/agubser369/baton-rouge-traffic-crash-aws.git
cd baton-rouge-traffic-crash-aws
```

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install project dependencies:

```bash
python -m pip install -r requirements.txt
```

Obtain the original Baton Rouge Traffic Crash Incidents
dataset and place the following source file in the
project root:

```text
Baton_Rouge_Traffic_Crash_Incidents_20261203.csv
```

Run the data profiling script:

```bash
python src/data_profile.py
```

Execute the local ETL pipeline:

```bash
python src/etl_pipeline.py
```

Validate the processed dataset:

```bash
python src/validate_data.py
```

The processed dataset and execution metrics are generated
in the results directory.

## AWS Deployment Overview

The cloud deployment uses the existing Python transformation
logic and a separate AWS Lambda handler.

The deployment package contains:

- lambda_function.py
- etl_pipeline.py

Lambda configuration:

| Setting | Value |
|---|---|
| Runtime | Python 3.13 |
| Architecture | x86_64 |
| Memory | 1,024 MB |
| Timeout | 60 seconds |
| Handler | lambda_function.lambda_handler |

Required environment variables:

| Variable | Purpose |
|---|---|
| S3_BUCKET | S3 bucket name |
| RAW_KEY | Source object key |
| PROCESSED_KEY | Destination object key |

The Lambda function uses its IAM execution role to access
Amazon S3 and Amazon CloudWatch.

The local Boto3 dependency is documented in requirements.txt.
The deployed function uses the Boto3 SDK provided by the
AWS-managed Python runtime.

## Limitations

- Validation was performed against one source dataset
  and one successful AWS Lambda execution.
- Matching outputs establish consistency under the tested
  conditions, not the accuracy of the original source data.
- Records with missing incident numbers were retained.
- Execution performance may vary across future invocations.
- The pipeline is manually invoked and is not designed
  as a production-scale automated ingestion system.
- SQL-based analysis and data cataloging remain in development.

## Project Status

- [x] GitHub repository and local development environment
- [x] Amazon S3 storage configuration
- [x] Source data profiling
- [x] Python ETL pipeline development
- [x] Local data quality validation
- [x] AWS IAM execution role configuration
- [x] AWS Lambda deployment
- [x] Successful cloud ETL execution
- [x] Amazon CloudWatch logging and retention
- [x] Processed S3 object verification
- [x] SHA-256 cross-environment integrity validation
- [ ] AWS Glue Data Catalog configuration
- [ ] Amazon Athena configuration
- [ ] Analytical SQL queries
- [ ] Final project documentation