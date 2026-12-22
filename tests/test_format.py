"""How values are written."""

from datetime import date

from paniers.format import day_in_words, public_name
from paniers.models import Signup


def test_a_day_is_written_in_words() -> None:
    assert day_in_words(date(2027, 1, 7)) == "jeudi 7 janvier 2027"


def test_the_first_of_a_month_is_1er() -> None:
    assert day_in_words(date(2027, 2, 1)) == "lundi 1er février 2027"


def test_a_public_name_hides_the_last_name() -> None:
    assert public_name(Signup(first_name="Élodie", last_name="vasseur")) == "Élodie V."
