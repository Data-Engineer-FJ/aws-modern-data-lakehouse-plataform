from pathlib import Path

PROJECT_STRUCTURE = [
".github/workflows",
"datasets/raw",
"datasets/samples",
"glue_jobs",
"data_quality",
"athena",
"terraform",
"tests",
"scripts",
"docs/diagrams",
"docs/screenshots",
]

FILES = [
"README.md",
"LICENSE",
".gitignore",
"requirements.txt",


".github/workflows/tests.yml",
".github/workflows/terraform.yml",

"glue_jobs/bronze_ingestion.py",
"glue_jobs/silver_transformation.py",
"glue_jobs/gold_aggregation.py",

"athena/create_tables.sql",
"athena/business_queries.sql",

"data_quality/customer_expectations.py",
"data_quality/order_expectations.py",
"data_quality/product_expectations.py",

"tests/conftest.py",
"tests/test_bronze.py",
"tests/test_silver.py",
"tests/test_gold.py",

"scripts/generate_data.py",
"scripts/validate_project.sh",

"terraform/providers.tf",
"terraform/variables.tf",
"terraform/s3.tf",
"terraform/iam.tf",
"terraform/glue.tf",
"terraform/athena.tf",
"terraform/catalog.tf",
"terraform/outputs.tf",


]

def create_structure():

    for folder in PROJECT_STRUCTURE:
        Path(folder).mkdir(parents=True, exist_ok=True)

    for file in FILES:
        Path(file).touch(exist_ok=True)

    print("Project structure created successfully.")


if __name__ == "__main__":
    create_structure()
