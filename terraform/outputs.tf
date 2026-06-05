output "bucket_name" {

  value = aws_s3_bucket.data_lake.bucket

}

output "glue_database" {

  value = aws_glue_catalog_database.lakehouse.name

}

output "athena_workgroup" {

  value = aws_athena_workgroup.lakehouse.name

}

output "glue_role_arn" {

  value = aws_iam_role.glue_role.arn

}

output "s3_bucket_arn" {

  value = aws_s3_bucket.data_lake.arn

}

output "glue_database_arn" {

  value = aws_glue_catalog_database.lakehouse.arn

}