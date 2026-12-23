
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from backend.app.core.config import get_settings


settings = get_settings()


database_url = URL.create(
    drivername="postgresql+psycopg",
    username=settings.db_user,
    password=settings.db_password.get_secret_value(),
    host=settings.db_host,
    port=settings.db_port,
    database=settings.db_name
)


engine = create_engine(
    database_url,
    pool_size=2,
    max_overflow=1,
    pool_pre_ping=True,
    connect_args={
        "connect_timeout": 10,
        "sslmode": "verify-full",
        "sslrootcert": settings.db_ssl_root_cert
    }
)
