from pathlib import Path

from data_quality.customer_expectations import validate_customers
from data_quality.order_expectations import validate_orders
from data_quality.product_expectations import validate_products


RAW_PATH = Path("datasets/raw")


def print_result(name, result):

    print(f"\n{name}")
    print("-" * 50)
    print("SUCCESS:", result["success"])


if __name__ == "__main__":

    customer_result = validate_customers(
        RAW_PATH / "customers.csv"
    )

    product_result = validate_products(
        RAW_PATH / "products.csv"
    )

    order_result = validate_orders(
        RAW_PATH / "orders.csv"
    )

    print_result(
        "CUSTOMERS",
        customer_result
    )

    print_result(
        "PRODUCTS",
        product_result
    )

    print_result(
        "ORDERS",
        order_result
    )