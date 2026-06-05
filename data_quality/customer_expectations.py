import pandas as pd
import great_expectations as gx


def validate_customers(path):

    df = pd.read_csv(path)

    gx_df = gx.from_pandas(df)

    gx_df.expect_column_values_to_not_be_null(
        "customer_id"
    )

    gx_df.expect_column_values_to_be_unique(
        "customer_id"
    )

    gx_df.expect_column_values_to_not_be_null(
        "email"
    )

    gx_df.expect_column_values_to_match_regex(
        "email",
        r"^[^@]+@[^@]+\.[^@]+$"
    )

    return gx_df.validate()