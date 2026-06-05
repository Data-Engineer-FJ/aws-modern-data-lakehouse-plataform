from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_PATH = PROJECT_ROOT / "datasets" / "raw"

BRONZE_PATH = PROJECT_ROOT / "data_lake" / "bronze"

SILVER_PATH = PROJECT_ROOT / "data_lake" / "silver"

GOLD_PATH = PROJECT_ROOT / "data_lake" / "gold"

LOG_PATH = PROJECT_ROOT / "logs"