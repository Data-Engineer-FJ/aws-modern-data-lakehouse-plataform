from diagrams import Diagram
from diagrams.aws.storage import S3
from diagrams.aws.analytics import Glue


with Diagram(
    "Medallion Architecture",
    filename="docs/architecture/medallion-architecture",
    show=False,
):

    raw = S3("Raw CSV")

    bronze = Glue("Bronze")

    silver = Glue("Silver")

    gold = Glue("Gold")

    raw >> bronze >> silver >> gold