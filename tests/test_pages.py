"""The pages, as a visitor sees them."""

import re

from flask.testing import FlaskClient

NOEMIE = {
    "first_name": "Noémie",
    "last_name": "Roussel",
    "email": "Noemie.Roussel@example.org",
    "arrival_time": "18:00",
}


def first_distribution(client: FlaskClient) -> str:
    """Return the address of the first distribution of the home page."""
    found = re.search(r'href="(/distributions/\d+)"', client.get("/").text)
    assert found is not None
    return found[1]


def test_the_health_page_answers(client: FlaskClient) -> None:
    assert client.get("/health").json == {"status": "ok"}


def test_the_home_page_lists_the_distributions_by_day(client: FlaskClient) -> None:
    text = client.get("/").text
    days = re.findall(r'<time datetime="([^"]+)">', text)
    assert days == ["2027-01-07", "2027-01-14", "2027-01-21", "2027-01-28", "2027-02-04"]
    assert "Il manque" in text


def test_a_distribution_shows_its_volunteers_without_their_last_name(client: FlaskClient) -> None:
    page = client.get(first_distribution(client)).text
    assert "Élodie V." in page
    assert "Vasseur" not in page
    assert "@example.org" not in page


def test_an_unknown_distribution_is_not_found(client: FlaskClient) -> None:
    answer = client.get("/distributions/999999")
    assert answer.status_code == 404
    assert "Page introuvable" in answer.text


def test_a_volunteer_signs_up(client: FlaskClient) -> None:
    page = first_distribution(client)
    answer = client.post(f"{page}/inscriptions", data=NOEMIE)
    assert answer.status_code == 303
    shown = client.get(answer.location).text
    assert "votre inscription est notée" in shown
    assert "Noémie R. (18\u00a0h)" in shown


def test_a_volunteer_signs_up_with_minutes(client: FlaskClient) -> None:
    page = first_distribution(client)
    data = NOEMIE | {"arrival_time": "17:45"}
    answer = client.post(f"{page}/inscriptions", data=data)
    assert answer.status_code == 303
    shown = client.get(answer.location).text
    assert "Noémie R. (17\u00a0h\u00a045)" in shown


def test_a_wrong_arrival_time_is_refused(client: FlaskClient) -> None:
    page = first_distribution(client)
    data = NOEMIE | {"arrival_time": "25:70"}
    answer = client.post(f"{page}/inscriptions", data=data)
    assert answer.status_code == 422
    assert "heure valide" in answer.text


def test_nobody_signs_up_twice(client: FlaskClient) -> None:
    page = first_distribution(client)
    client.post(f"{page}/inscriptions", data=NOEMIE)
    again = client.post(f"{page}/inscriptions", data=NOEMIE | {"email": NOEMIE["email"].lower()})
    assert again.status_code == 422
    assert "déjà inscrite" in again.text


def test_a_wrong_form_says_what_to_fix_and_keeps_the_rest(client: FlaskClient) -> None:
    page = first_distribution(client)
    answer = client.post(f"{page}/inscriptions", data=NOEMIE | {"email": "noemie"})
    assert answer.status_code == 422
    assert 'aria-describedby="email-error"' in answer.text
    assert 'value="Noémie"' in answer.text


def test_what_a_visitor_types_is_escaped(client: FlaskClient) -> None:
    page = first_distribution(client)
    answer = client.post(
        f"{page}/inscriptions", data=NOEMIE | {"first_name": "<b>N</b>"}, follow_redirects=True
    )
    assert "&lt;b&gt;N&lt;/b&gt;" in answer.text
    assert "<b>" not in answer.text


def test_the_volunteers_page_lists_all_volunteers(client: FlaskClient) -> None:
    page = first_distribution(client)
    client.post(f"{page}/inscriptions", data=NOEMIE)

    answer = client.get("/benevoles")
    assert answer.status_code == 200
    text = answer.text
    assert "Noémie R." in text
    assert "Noémie Roussel" not in text
    assert "<td>1</td>" in text
