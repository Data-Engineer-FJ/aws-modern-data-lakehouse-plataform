from diagrams import Diagram, Cluster
from diagrams.aws.storage import S3
from diagrams.aws.analytics import Athena
from diagrams.aws.analytics import GlueDataCatalog
from diagrams.aws.analytics import Glue
from diagrams.aws.analytics import Quicksight


with Diagram(
    "AWS Modern Data Lakehouse Architecture",
    filename="docs/architecture/aws-modern-data-lakehouse",
    show=False,
):

    datasets = S3("CSV Datasets")

    with Cluster("Medallion Architecture"):

        bronze = Glue("Bronze Layer")

        silver = Glue("Silver Layer")

        gold = Glue("Gold Layer")

    catalog = GlueDataCatalog("Glue Catalog")

    athena = Athena("Athena")

    quicksight = Quicksight("QuickSight")

    datasets >> bronze >> silver >> gold

    gold >> catalog >> athena >> quicksight