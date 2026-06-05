#!/bin/bash

set -e

echo "===================================="
echo "AWS Modern Data Lakehouse Evidence"
echo "===================================="

mkdir -p docs/evidence

echo "[1/8] Project Structure..."
tree -L 3 > docs/evidence/project-structure.txt

echo "[2/8] Bronze Layer..."
tree data_lake/bronze > docs/evidence/bronze-layer.txt

echo "[3/8] Silver Layer..."
tree data_lake/silver > docs/evidence/silver-layer.txt

echo "[4/8] Gold Layer..."
tree data_lake/gold > docs/evidence/gold-layer.txt

echo "[5/8] Terraform Validation..."

terraform -chdir=terraform validate \
> docs/evidence/terraform-validation.txt

echo "[6/8] Pytest Results..."
pytest -v --tb=short > docs/evidence/pytest-results.txt

echo "[7/8] Data Quality Validation..."
python -m data_quality.run_validations > docs/evidence/data-quality.txt

echo "[8/8] Gold Metrics Preview..."

python << EOF > docs/evidence/gold-metrics.txt
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("EvidenceGeneration")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")



df = spark.read.parquet(
    "data_lake/gold/gold_sales_metrics"
)

df.show(20, truncate=False)

spark.stop()
EOF

echo ""
echo "===================================="
echo "Evidence Generated Successfully"
echo "===================================="

echo ""
echo "Files created:"
echo ""

ls -lh docs/evidence

