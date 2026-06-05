resource "aws_iam_role" "glue_role" {

  name = "glue-service-role"

  assume_role_policy = jsonencode({

    Version = "2012-10-17"

    Statement = [

      {

        Action = "sts:AssumeRole"

        Effect = "Allow"

        Principal = {

          Service = "glue.amazonaws.com"

        }

      }

    ]

  })

}


resource "aws_iam_role_policy_attachment" "glue_service" {

  role = aws_iam_role.glue_role.name

  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole"

}


resource "aws_iam_role_policy" "glue_s3_access" {

  name = "glue-s3-access"

  role = aws_iam_role.glue_role.id

  policy = jsonencode({

    Version = "2012-10-17"

    Statement = [

      {

        Effect = "Allow"

        Action = [

          "s3:GetObject",
          "s3:PutObject",
          "s3:DeleteObject",
          "s3:ListBucket",
          "s3:GetBucketLocation"

        ]

        Resource = [

          aws_s3_bucket.data_lake.arn,
          "${aws_s3_bucket.data_lake.arn}/*"

        ]

      }

    ]

  })

}