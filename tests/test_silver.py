from config.settings import SILVER_PATH


def test_silver_customers_exists():

    assert (
        SILVER_PATH / "customers"
    ).exists()


def test_silver_orders_exists():

    assert (
        SILVER_PATH / "orders"
    ).exists()


def test_silver_products_exists():

    assert (
        SILVER_PATH / "products"
    ).exists()


def test_silver_customers_has_rows(spark):

    df = spark.read.parquet(
        str(SILVER_PATH / "customers")
    )

    assert df.count() > 0


def test_silver_orders_has_rows(spark):

    df = spark.read.parquet(
        str(SILVER_PATH / "orders")
    )

    assert df.count() > 0


def test_silver_products_has_rows(spark):

    df = spark.read.parquet(
        str(SILVER_PATH / "products")
    )

    assert df.count() > 0


def test_silver_products_positive_price(spark):

    df = spark.read.parquet(
        str(SILVER_PATH / "products")
    )

    assert (
        df.filter(
            df.price <= 0
        ).count()
        == 0
    )


def test_silver_products_positive_stock(spark):

    df = spark.read.parquet(
        str(SILVER_PATH / "products")
    )

    assert (
        df.filter(
            df.stock < 0
        ).count()
        == 0
    )


def test_silver_orders_positive_amount(spark):

    df = spark.read.parquet(
        str(SILVER_PATH / "orders")
    )

    assert (
        df.filter(
            df.total_amount <= 0
        ).count()
        == 0
    )