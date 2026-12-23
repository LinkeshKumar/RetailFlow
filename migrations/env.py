
from alembic import context

from backend.app.database.connection import engine
from backend.app.models import Base


target_metadata = Base.metadata


def include_name(name, type_, parent_names):

    if type_ == "schema":
        return name == "retail"

    return True


def run_migrations_offline():

    context.configure(
        url=engine.url,
        target_metadata=target_metadata,
        literal_binds=True,
        version_table_schema="retail"
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():

    with engine.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            include_schemas=True,
            include_name=include_name,
            version_table_schema="retail"
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():

    run_migrations_offline()

else:

    run_migrations_online()
