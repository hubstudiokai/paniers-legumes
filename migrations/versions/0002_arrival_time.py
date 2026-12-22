"""Add arrival_time to signups"""

import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "signups",
        sa.Column("arrival_time", sa.Text(), nullable=False, server_default="17:30"),
    )


def downgrade() -> None:
    op.drop_column("signups", "arrival_time")
