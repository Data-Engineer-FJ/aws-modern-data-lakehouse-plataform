import pandas as pd
import great_expectations as gx


def validate_orders(path):

    df = pd.read_csv(path)

    gx_df = gx.from_pandas(df)

    gx_df.expect_column_values_to_be_unique(
        "order_id"
    )

    gx_df.expect_column_values_to_be_between(
        "quantity",
        min_value=1
    )

    gx_df.expect_column_values_to_be_between(
        "total_amount",
        min_value=0
    )

    gx_df.expect_column_values_to_not_be_null(
        "customer_id"
    )

    gx_df.expect_column_values_to_not_be_null(
        "product_id"
    )

    return gx_df.validate()