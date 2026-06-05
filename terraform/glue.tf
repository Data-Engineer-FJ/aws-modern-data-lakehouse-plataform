resource "aws_glue_job" "bronze_ingestion" {

  name     = "bronze-ingestion-job"
  role_arn = aws_iam_role.glue_role.arn

  command {

    script_location = "s3://${aws_s3_bucket.data_lake.bucket}/scripts/bronze_ingestion.py"

    python_version = "3"

  }

  glue_version = "5.0"

  worker_type = "G.1X"

  number_of_workers = 2

}

resource "aws_glue_job" "silver_transformation" {

  name     = "silver-transformation-job"
  role_arn = aws_iam_role.glue_role.arn

  command {

    script_location = "s3://${aws_s3_bucket.data_lake.bucket}/scripts/silver_transformation.py"

    python_version = "3"

  }

  glue_version = "5.0"

  worker_type = "G.1X"

  number_of_workers = 2

}
resource "aws_glue_job" "gold_aggregation" {

  name     = "gold-aggregation-job"
  role_arn = aws_iam_role.glue_role.arn

  command {

    script_location = "s3://${aws_s3_bucket.data_lake.bucket}/scripts/gold_aggregation.py"

    python_version = "3"

  }

  glue_version = "5.0"

  worker_type = "G.1X"

  number_of_workers = 2

  execution_class = "STANDARD"
}