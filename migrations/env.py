"""Runs the migrations on the database that `DATABASE_URL` names."""

from logging.config import fileConfig

from alembic import context

from paniers.database import connect
from paniers.models import Base

if context.config.config_file_name is not None:
    fileConfig(context.config.config_file_name, disable_existing_loggers=False)

with connect().connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
