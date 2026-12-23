
from sqlalchemy import text

from backend.app.database.connection import engine


def test_connection():

    try:

        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT 1")
            )

            print("Database connection successful.")
            print("Query result:", result.scalar_one())

    finally:

        engine.dispose()


if __name__ == "__main__":
    test_connection()
