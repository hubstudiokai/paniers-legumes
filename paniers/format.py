"""How the site writes values in French."""

from datetime import date

from paniers.models import Signup

DAYS = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche")
MONTHS = (
    "janvier",
    "février",
    "mars",
    "avril",
    "mai",
    "juin",
    "juillet",
    "août",
    "septembre",
    "octobre",
    "novembre",
    "décembre",
)


def day_in_words(day: date) -> str:
    """Return a day such as « vendredi 1er janvier 2027 »."""
    number = "1er" if day.day == 1 else str(day.day)
    return f"{DAYS[day.weekday()]} {number} {MONTHS[day.month - 1]} {day.year}"


def format_time(time_str: str) -> str:
    """Format time string HH:MM as « 17\u00a0h\u00a030 »."""
    try:
        hours, minutes = time_str.split(":")
        hours_str = str(int(hours))
        if minutes == "00":
            return f"{hours_str}\u00a0h"
        return f"{hours_str}\u00a0h\u00a0{minutes}"
    except (ValueError, AttributeError):
        return time_str


def public_name(person: Signup) -> str:
    """Return the name a public page may show: the first name and an initial, « Élodie V. »."""
    base = f"{person.first_name} {person.last_name[0].upper()}."
    if person.arrival_time:
        return f"{base} ({format_time(person.arrival_time)})"
    return base
