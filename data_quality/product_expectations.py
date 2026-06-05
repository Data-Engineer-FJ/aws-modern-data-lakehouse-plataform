import pandas as pd
import great_expectations as gx


def validate_products(path):

    df = pd.read_csv(path)

    gx_df = gx.from_pandas(df)

    gx_df.expect_column_values_to_be_unique(
        "product_id"
    )

    gx_df.expect_column_values_to_be_between(
        "price",
        min_value=0
    )

    gx_df.expect_column_values_to_be_between(
        "stock",
        min_value=0
    )

    return gx_df.validate()