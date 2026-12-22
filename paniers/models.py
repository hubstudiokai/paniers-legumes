"""What the database holds. A change here needs a migration (`migrations/versions/`)."""

from datetime import date

from sqlalchemy import CheckConstraint, ForeignKey, Identity, Text, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """The tables."""


class Distribution(Base):
    """A day when the baskets are handed out, and how many volunteers it needs."""

    __tablename__ = "distributions"
    __table_args__ = (CheckConstraint("needed > 0", name="ck_distributions_needed"),)

    id: Mapped[int] = mapped_column(Identity(), primary_key=True)
    day: Mapped[date]
    place: Mapped[str] = mapped_column(Text)
    needed: Mapped[int]
    signups: Mapped[list["Signup"]] = relationship(
        order_by="Signup.id", cascade="all, delete-orphan"
    )


class Signup(Base):
    """A volunteer who comes to a distribution. The e-mail address, in lower case, tells who."""

    __tablename__ = "signups"
    __table_args__ = (
        UniqueConstraint("distribution_id", "email", name="uq_signups_distribution_id_email"),
    )

    id: Mapped[int] = mapped_column(Identity(), primary_key=True)
    distribution_id: Mapped[int] = mapped_column(
        ForeignKey("distributions.id", name="fk_signups_distribution_id", ondelete="CASCADE")
    )
    first_name: Mapped[str] = mapped_column(Text)
    last_name: Mapped[str] = mapped_column(Text)
    email: Mapped[str] = mapped_column(Text)
    arrival_time: Mapped[str] = mapped_column(Text)
