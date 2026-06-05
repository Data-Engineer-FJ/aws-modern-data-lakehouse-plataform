from diagrams import Diagram
from diagrams.onprem.iac import Terraform
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.aws.analytics import Athena
from diagrams.aws.analytics import Glue
from diagrams.aws.analytics import GlueDataCatalog


with Diagram(
    "Terraform Infrastructure",
    filename="docs/architecture/terraform-infrastructure",
    show=False,
):

    tf = Terraform("Terraform")

    s3 = S3("S3 Data Lake")

    iam = IAM("IAM")

    glue = Glue("Glue Jobs")

    catalog = GlueDataCatalog("Glue Catalog")

    athena = Athena("Athena")

    tf >> [s3, iam, glue, catalog, athena]