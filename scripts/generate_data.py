from faker import Faker
import pandas as pd
import random
from pathlib import Path

fake = Faker()

RAW_PATH = Path("datasets/raw")

RAW_PATH.mkdir(parents=True, exist_ok=True)

CUSTOMERS = 10000
PRODUCTS = 500
ORDERS = 100000


def generate_customers():

    cities = [
        "Lima",
        "Arequipa",
        "Cusco",
        "Trujillo",
        "Chiclayo"
    ]

    segments = [
        "Bronze",
        "Silver",
        "Gold"
    ]

    data = []

    for customer_id in range(1, CUSTOMERS + 1):

        data.append({
            "customer_id": customer_id,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
            "city": random.choice(cities),
            "country": "Peru",
            "registration_date": fake.date_between(
                start_date="-5y",
                end_date="today"
            ),
            "customer_segment": random.choice(segments)
        })

    df = pd.DataFrame(data)

    df.to_csv(
        RAW_PATH / "customers.csv",
        index=False
    )


def generate_products():

    categories = [
        "Electronics",
        "Home",
        "Sports",
        "Fashion",
        "Books"
    ]

    data = []

    for product_id in range(1, PRODUCTS + 1):

        data.append({
            "product_id": product_id,
            "product_name": fake.word().title(),
            "category": random.choice(categories),
            "brand": fake.company(),
            "price": round(random.uniform(20, 5000), 2),
            "stock": random.randint(10, 500)
        })

    df = pd.DataFrame(data)

    df.to_csv(
        RAW_PATH / "products.csv",
        index=False
    )


def generate_orders():

    channels = [
        "WEB",
        "APP",
        "POS",
        "ATM"
    ]

    statuses = [
        "SUCCESS",
        "FAILED",
        "PENDING"
    ]

    payments = [
        "CREDIT_CARD",
        "DEBIT_CARD",
        "TRANSFER"
    ]

    data = []

    for order_id in range(1, ORDERS + 1):

        quantity = random.randint(1, 5)

        amount = round(
            quantity * random.uniform(20, 5000),
            2
        )

        data.append({
            "order_id": order_id,
            "customer_id": random.randint(1, CUSTOMERS),
            "product_id": random.randint(1, PRODUCTS),
            "quantity": quantity,
            "order_date": fake.date_between(
                start_date="-2y",
                end_date="today"
            ),
            "channel": random.choice(channels),
            "payment_method": random.choice(payments),
            "order_status": random.choice(statuses),
            "total_amount": amount
        })

    df = pd.DataFrame(data)

    df.to_csv(
        RAW_PATH / "orders.csv",
        index=False
    )


if __name__ == "__main__":

    print("Generating customers...")
    generate_customers()

    print("Generating products...")
    generate_products()

    print("Generating orders...")
    generate_orders()

    print("Done.")