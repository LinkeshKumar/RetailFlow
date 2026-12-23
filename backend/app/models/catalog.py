
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    DateTime,
    Identity,
    Numeric,
    String,
    func,
    true
)

from sqlalchemy.orm import Mapped, mapped_column

from backend.app.models.base import Base


class Store(Base):

    __tablename__ = "stores"

    id: Mapped[int] = mapped_column(
        BigInteger, Identity(), primary_key=True
    )

    store_code: Mapped[str] = mapped_column(
        String(30), unique=True, nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(150), nullable=False
    )

    city: Mapped[str] = mapped_column(String(100))

    state: Mapped[str] = mapped_column(String(50))

    active: Mapped[bool] = mapped_column(
        Boolean, server_default=true()
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )


class Product(Base):

    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint(
            "unit_price >= 0",
            name="ck_products_unit_price"
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger, Identity(), primary_key=True
    )

    sku: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )

    name: Mapped[str] = mapped_column(String(150))

    category: Mapped[str] = mapped_column(String(100))

    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2)
    )

    active: Mapped[bool] = mapped_column(
        Boolean, server_default=true()
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )


class Supplier(Base):

    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(
        BigInteger, Identity(), primary_key=True
    )

    supplier_code: Mapped[str] = mapped_column(
        String(30), unique=True, nullable=False
    )

    name: Mapped[str] = mapped_column(String(150))

    country: Mapped[str] = mapped_column(String(100))

    active: Mapped[bool] = mapped_column(
        Boolean, server_default=true()
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
