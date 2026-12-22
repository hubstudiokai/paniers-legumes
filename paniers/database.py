"""The connection to PostgreSQL."""

import os

from sqlalchemy import Engine, create_engine, make_url


def connect() -> Engine:
    """Return the engine of `DATABASE_URL`, such as `postgresql://app@127.0.0.1:5432/app`.

    `DATABASE_SCHEMA`, when set, names the schema that holds the tables: the tests use one of
    their own, so that they never touch the data you see in the site.
    """
    url = make_url(os.environ["DATABASE_URL"]).set(drivername="postgresql+psycopg")
    schema = os.environ.get("DATABASE_SCHEMA")
    options = {"options": f"-csearch_path={schema}"} if schema else {}
    return create_engine(url, pool_pre_ping=True, connect_args=options)
