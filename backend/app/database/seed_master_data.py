
from decimal import Decimal

from sqlalchemy import select, func
from sqlalchemy.dialects.postgresql import insert

from backend.app.database.connection import engine
from backend.app.models import Store, Product, Supplier


def generate_stores():

    cities = [
        "Dallas",
        "Fort Worth",
        "Irving",
        "Plano",
        "Arlington",
        "Austin",
        "Houston",
        "San Antonio",
        "El Paso",
        "Lubbock"
    ]

    return [
        {
            "store_code": f"ST-{i:03d}",
            "name": f"RetailFlow {city}",
            "city": city,
            "state": "Texas"
        }
        for i, city in enumerate(cities, start=1)
    ]


def generate_products():

    catalog = {
        "Grocery": [
            ("Rice 5 kg", 1200),
            ("Milk 1 gallon", 350),
            ("Bread", 250),
            ("Cooking Oil", 650),
            ("Pasta", 300)
        ],
        "Electronics": [
            ("Headphones", 3500),
            ("Keyboard", 2500),
            ("Mouse", 1500),
            ("Monitor", 18000),
            ("Bluetooth Speaker", 4500)
        ],
        "Clothing": [
            ("T-Shirt", 1200),
            ("Jeans", 3000),
            ("Jacket", 4500),
            ("Socks", 500),
            ("Sweatshirt", 2500)
        ],
        "Home": [
            ("Pillow", 1500),
            ("Bed Sheet", 2500),
            ("Towel", 800),
            ("Curtain", 2000),
            ("Storage Box", 1200)
        ],
        "Personal Care": [
            ("Shampoo", 700),
            ("Conditioner", 750),
            ("Soap", 300),
            ("Toothpaste", 450),
            ("Moisturizer", 1000)
        ],
        "Kitchen": [
            ("Frying Pan", 2000),
            ("Knife Set", 3500),
            ("Mixing Bowl", 1000),
            ("Water Bottle", 1500),
            ("Cutting Board", 900)
        ],
        "Sports": [
            ("Yoga Mat", 2000),
            ("Dumbbell", 2500),
            ("Football", 1500),
            ("Jump Rope", 800),
            ("Exercise Band", 1200)
        ],
        "Office": [
            ("Notebook", 400),
            ("Pen Set", 600),
            ("Desk Lamp", 2500),
            ("Calculator", 1500),
            ("File Organizer", 1200)
        ],
        "Cleaning": [
            ("Detergent", 1000),
            ("Floor Cleaner", 700),
            ("Dish Soap", 400),
            ("Glass Cleaner", 500),
            ("Cleaning Brush", 600)
        ],
        "Toys": [
            ("Puzzle", 1000),
            ("Toy Car", 800),
            ("Building Blocks", 2500),
            ("Board Game", 2000),
            ("Teddy Bear", 1500)
        ]
    }

    products = []
    product_id = 1

    for category, items in catalog.items():

        for name, base_price_cents in items:

            for variant, multiplier in [
                ("Value", Decimal("0.90")),
                ("Premium", Decimal("1.20"))
            ]:

                price = (
                    Decimal(base_price_cents)
                    / Decimal("100")
                    * multiplier
                ).quantize(Decimal("0.01"))

                products.append({
                    "sku": f"SKU-{product_id:04d}",
                    "name": f"{variant} {name}",
                    "category": category,
                    "unit_price": price
                })

                product_id += 1

    return products


def generate_suppliers():

    return [
        {
            "supplier_code": f"SUP-{i:03d}",
            "name": f"RetailFlow Supplier {i:02d}",
            "country": "USA"
        }
        for i in range(1, 26)
    ]


def insert_records(connection, table, records, unique_column):

    statement = insert(table).values(records)

    statement = statement.on_conflict_do_nothing(
        index_elements=[unique_column]
    )

    connection.execute(statement)


def seed_master_data():

    stores = generate_stores()
    products = generate_products()
    suppliers = generate_suppliers()

    try:

        with engine.begin() as connection:

            insert_records(
                connection, Store.__table__,
                stores, "store_code"
            )

            insert_records(
                connection, Product.__table__,
                products, "sku"
            )

            insert_records(
                connection, Supplier.__table__,
                suppliers, "supplier_code"
            )

            store_count = connection.scalar(
                select(func.count()).select_from(Store)
            )

            product_count = connection.scalar(
                select(func.count()).select_from(Product)
            )

            supplier_count = connection.scalar(
                select(func.count()).select_from(Supplier)
            )

        print("Master data inserted successfully.")
        print(f"Total stores: {store_count}")
        print(f"Total products: {product_count}")
        print(f"Total suppliers: {supplier_count}")

    finally:

        engine.dispose()


if __name__ == "__main__":
    seed_master_data()
