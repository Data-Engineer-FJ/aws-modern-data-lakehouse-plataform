from config.settings import RAW_PATH, BRONZE_PATH


def test_customers_file_exists():

    assert (
        RAW_PATH / "customers.csv"
    ).exists()


def test_orders_file_exists():

    assert (
        RAW_PATH / "orders.csv"
    ).exists()


def test_products_file_exists():

    assert (
        RAW_PATH / "products.csv"
    ).exists()


def test_bronze_customers_exists():

    assert (
        BRONZE_PATH / "customers"
    ).exists()


def test_bronze_orders_exists():

    assert (
        BRONZE_PATH / "orders"
    ).exists()


def test_bronze_products_exists():

    assert (
        BRONZE_PATH / "products"
    ).exists()


def test_bronze_customers_has_rows(spark):

    df = spark.read.parquet(
        str(BRONZE_PATH / "customers")
    )

    assert df.count() > 0


def test_bronze_orders_has_rows(spark):

    df = spark.read.parquet(
        str(BRONZE_PATH / "orders")
    )

    assert df.count() > 0


def test_bronze_products_has_rows(spark):

    df = spark.read.parquet(
        str(BRONZE_PATH / "products")
    )

    assert df.count() > 0