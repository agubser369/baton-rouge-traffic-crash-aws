
"""
Baton Rouge Traffic Crash Analysis
AWS Cloud Data Engineering Project

Purpose:
Execute the existing Python ETL pipeline in AWS Lambda
using Amazon S3 as the source and destination.
"""

import os
import io
import json
import logging

import boto3

from etl_pipeline import transform_data


# Configure CloudWatch execution logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    """Execute the cloud-based ETL pipeline."""

    # Retrieve Lambda environment variables
    bucket = os.environ["S3_BUCKET"]
    raw_key = os.environ["RAW_KEY"]
    processed_key = os.environ["PROCESSED_KEY"]

    # Initialize Amazon S3 client
    s3 = boto3.client("s3")

    logger.info("Starting Baton Rouge traffic crash ETL pipeline")

    try:

        # EXTRACT
        logger.info("Extracting raw dataset from Amazon S3")

        response = s3.get_object(
            Bucket=bucket,
            Key=raw_key
        )

        with response["Body"] as body:
            raw_data = body.read().decode("utf-8-sig")

        input_stream = io.StringIO(
            raw_data,
            newline=""
        )

        output_stream = io.StringIO(newline="")

        # TRANSFORM
        logger.info("Transforming and validating source records")

        metrics = transform_data(
            input_stream,
            output_stream
        )

        # LOAD
        logger.info("Writing processed dataset to Amazon S3")

        s3.put_object(
            Bucket=bucket,
            Key=processed_key,
            Body=output_stream.getvalue().encode("utf-8"),
            ContentType="text/csv"
        )

        # Record ETL metrics in CloudWatch
        logger.info(
            "ETL metrics: %s",
            json.dumps(metrics)
        )

        logger.info("ETL pipeline completed successfully")

        return {
            "statusCode": 200,
            "message": "ETL pipeline completed successfully",
            "source": f"s3://{bucket}/{raw_key}",
            "destination": f"s3://{bucket}/{processed_key}",
            "metrics": metrics
        }

    except Exception:

        logger.exception("ETL pipeline execution failed")

        raise
