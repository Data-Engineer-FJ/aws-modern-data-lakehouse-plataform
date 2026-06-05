resource "aws_s3_bucket" "data_lake" {

  bucket = "${var.project_name}-${var.environment}-001"

  tags = {

    Project     = var.project_name
    Environment = var.environment
    Owner       = var.owner
    ManagedBy   = "Terraform"
    Layer       = "Lakehouse"

  }

}

resource "aws_s3_object" "bronze" {

  bucket = aws_s3_bucket.data_lake.id

  key = "bronze/"

}

resource "aws_s3_object" "silver" {

  bucket = aws_s3_bucket.data_lake.id

  key = "silver/"

}

resource "aws_s3_object" "gold" {

  bucket = aws_s3_bucket.data_lake.id

  key = "gold/"

}

resource "aws_s3_object" "athena_results" {

  bucket = aws_s3_bucket.data_lake.id

  key = "athena-results/"

}

resource "aws_s3_object" "scripts" {

  bucket = aws_s3_bucket.data_lake.id

  key = "scripts/"

}

resource "aws_s3_bucket_versioning" "data_lake_versioning" {

  bucket = aws_s3_bucket.data_lake.id

  versioning_configuration {

    status = "Enabled"

  }

}

resource "aws_s3_bucket_server_side_encryption_configuration" "data_lake_encryption" {

  bucket = aws_s3_bucket.data_lake.id

  rule {

    apply_server_side_encryption_by_default {

      sse_algorithm = "AES256"

    }

  }

}