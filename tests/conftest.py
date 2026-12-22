"""The tests run on PostgreSQL, in a schema of their own that they make and drop."""

from collections.abc import Iterator
from uuid import uuid4

import pytest
from alembic import command
from alembic.config import Config
from flask.testing import FlaskClient
from sqlalchemy import text

from paniers import create_app
from paniers.database import connect
from paniers.seed import seed


@pytest.fixture
def client() -> Iterator[FlaskClient]:
    """Return a visitor of the site, on a new schema, migrated and filled."""
    schema = f"test_{uuid4().hex}"
    owner = connect()
    with owner.begin() as connection:
        connection.execute(text(f"CREATE SCHEMA {schema}"))
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("DATABASE_SCHEMA", schema)
        command.upgrade(Config("alembic.ini"), "head")
        seed()
        app = create_app()
        yield app.test_client()
        app.extensions["database"].dispose()
    with owner.begin() as connection:
        connection.execute(text(f"DROP SCHEMA {schema} CASCADE"))
    owner.dispose()
