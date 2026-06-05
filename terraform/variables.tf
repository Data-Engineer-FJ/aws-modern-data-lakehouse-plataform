variable "project_name" {

  description = "Project Name"

  type = string

  default = "aws-modern-data-lakehouse"

}

variable "environment" {

  description = "Environment"

  type = string

  default = "dev"

}

variable "aws_region" {

  description = "AWS Region"

  type = string

  default = "us-east-1"

}

variable "owner" {

  description = "Resource Owner"

  type = string

  default = "DataEngineering"

}