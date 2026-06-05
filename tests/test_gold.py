from config.settings import GOLD_PATH


def test_gold_customer_metrics_exists():

    assert (
        GOLD_PATH / "gold_customer_metrics"
    ).exists()


def test_gold_product_metrics_exists():

    assert (
        GOLD_PATH / "gold_product_metrics"
    ).exists()


def test_gold_sales_metrics_exists():

    assert (
        GOLD_PATH / "gold_sales_metrics"
    ).exists()


# --------------------------------------------------
# Gold Sales Metrics
# --------------------------------------------------

def test_gold_sales_has_rows(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_sales_metrics")
    )

    assert df.count() > 0


def test_gold_sales_expected_columns(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_sales_metrics")
    )

    expected_columns = {
        "city",
        "total_orders",
        "total_revenue",
        "avg_ticket",
        "processing_timestamp",
        "dataset_name"
    }

    assert expected_columns.issubset(
        set(df.columns)
    )


def test_gold_sales_positive_revenue(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_sales_metrics")
    )

    assert (
        df.filter(
            df.total_revenue < 0
        ).count()
        == 0
    )


def test_gold_sales_positive_avg_ticket(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_sales_metrics")
    )

    assert (
        df.filter(
            df.avg_ticket <= 0
        ).count()
        == 0
    )


# --------------------------------------------------
# Gold Customer Metrics
# --------------------------------------------------

def test_gold_customers_has_rows(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_customer_metrics")
    )

    assert df.count() > 0


def test_gold_customers_expected_columns(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_customer_metrics")
    )

    expected_columns = {
        "customer_segment",
        "total_customers",
        "processing_timestamp",
        "dataset_name"
    }

    assert expected_columns.issubset(
        set(df.columns)
    )


def test_gold_customers_positive_count(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_customer_metrics")
    )

    assert (
        df.filter(
            df.total_customers <= 0
        ).count()
        == 0
    )


# --------------------------------------------------
# Gold Product Metrics
# --------------------------------------------------

def test_gold_products_has_rows(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_product_metrics")
    )

    assert df.count() > 0


def test_gold_products_expected_columns(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_product_metrics")
    )

    expected_columns = {
        "category",
        "total_products",
        "avg_price",
        "total_stock",
        "processing_timestamp",
        "dataset_name"
    }

    assert expected_columns.issubset(
        set(df.columns)
    )


def test_gold_products_positive_price(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_product_metrics")
    )

    assert (
        df.filter(
            df.avg_price < 0
        ).count()
        == 0
    )


def test_gold_products_positive_stock(spark):

    df = spark.read.parquet(
        str(GOLD_PATH / "gold_product_metrics")
    )

    assert (
        df.filter(
            df.total_stock < 0
        ).count()
        == 0
    )