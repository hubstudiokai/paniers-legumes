"""Fills an empty database with invented distributions and volunteers: `python -m paniers.seed`."""

from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from paniers.database import connect
from paniers.models import Distribution, Signup

PEOPLE = {
    "amina": ("Amina", "Diallo", "amina.diallo@example.org", "17h30"),
    "bruno": ("Bruno", "Lefort", "bruno.lefort@example.org", "18h00"),
    "celine": ("Céline", "Marchetti", "celine.marchetti@example.org", "17h45"),
    "elodie": ("Élodie", "Vasseur", "elodie.vasseur@example.org", "17h30"),
    "farid": ("Farid", "Naceri", "farid.naceri@example.org", "18h15"),
    "zoe": ("Zoé", "Kerbrat", "zoe.kerbrat@example.org", "17h30"),
}
DISTRIBUTIONS = (
    (date(2027, 1, 7), "Halle du Canal", 4, ("amina", "bruno", "elodie")),
    (date(2027, 1, 14), "Halle du Canal", 3, ("farid", "elodie", "zoe")),
    (date(2027, 1, 21), "Cour de l’école Jean-Macé", 4, ("celine", "elodie")),
    (date(2027, 1, 28), "Halle du Canal", 3, ()),
    (date(2027, 2, 4), "Halle du Canal", 2, ("bruno",)),
)


def seed() -> None:
    """Add the invented data; change nothing when the database already holds a distribution."""
    with Session(connect()) as session, session.begin():
        if session.scalar(select(Distribution.id).limit(1)) is not None:
            print("The database already holds data: nothing added.")
            return
        for day, place, needed, names in DISTRIBUTIONS:
            signups = [
                Signup(first_name=first, last_name=last, email=email, arrival_time=arrival)
                for first, last, email, arrival in (PEOPLE[name] for name in names)
            ]
            session.add(Distribution(day=day, place=place, needed=needed, signups=signups))
    print(f"{len(DISTRIBUTIONS)} distributions added.")


if __name__ == "__main__":
    seed()
