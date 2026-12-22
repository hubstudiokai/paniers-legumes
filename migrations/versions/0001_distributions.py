"""The distributions and the volunteers who signed up."""

import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "distributions",
        sa.Column("id", sa.Integer(), sa.Identity(), nullable=False),
        sa.Column("day", sa.Date(), nullable=False),
        sa.Column("place", sa.Text(), nullable=False),
        sa.Column("needed", sa.Integer(), nullable=False),
        sa.CheckConstraint("needed > 0", name="ck_distributions_needed"),
        sa.PrimaryKeyConstraint("id", name="pk_distributions"),
    )
    op.create_table(
        "signups",
        sa.Column("id", sa.Integer(), sa.Identity(), nullable=False),
        sa.Column("distribution_id", sa.Integer(), nullable=False),
        sa.Column("first_name", sa.Text(), nullable=False),
        sa.Column("last_name", sa.Text(), nullable=False),
        sa.Column("email", sa.Text(), nullable=False),
        sa.ForeignKeyConstraint(
            ["distribution_id"],
            ["distributions.id"],
            name="fk_signups_distribution_id",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name="pk_signups"),
        sa.UniqueConstraint("distribution_id", "email", name="uq_signups_distribution_id_email"),
    )


def downgrade() -> None:
    op.drop_table("signups")
    op.drop_table("distributions")
