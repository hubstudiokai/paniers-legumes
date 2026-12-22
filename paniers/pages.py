"""The site's pages."""

import re
import unicodedata

from flask import Blueprint, abort, current_app, redirect, render_template, request, url_for
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from werkzeug.wrappers import Response

from paniers.models import Distribution, Signup

pages = Blueprint("pages", __name__)

TIME = re.compile(r"([01]?[0-9]|2[0-3]):[0-5][0-9]")
EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
NAME_CHARACTERS = 60
EMAIL_CHARACTERS = 254


def database() -> Session:
    """Return a new session on the site's database."""
    return Session(current_app.extensions["database"])


@pages.get("/health")
def health() -> dict[str, str]:
    """Say that the site and its database answer."""
    with database() as session:
        session.execute(text("SELECT 1"))
    return {"status": "ok"}


@pages.get("/")
def home() -> str:
    """Show every distribution, in the order of their days."""
    with database() as session:
        found = session.scalars(select(Distribution).order_by(Distribution.day)).all()
        distributions = []
        for d in found:
            distributions.append(
                {
                    "id": d.id,
                    "day": d.day,
                    "place": d.place,
                    "missing": max(0, d.needed - len(d.signups)),
                }
            )
        return render_template("home.html", distributions=distributions)


@pages.get("/association")
def association() -> str:
    """Say who the association is."""
    return render_template("association.html")


@pages.get("/distributions/<int:distribution_id>")
def distribution(distribution_id: int) -> str:
    """Show a distribution, its volunteers and the form to sign up."""
    with database() as session:
        found = session.get(Distribution, distribution_id) or abort(404)
        done = request.args.get("inscription") == "ok"
        return render_template(
            "distribution.html", distribution=found, done=done, typed={}, errors={}
        )


@pages.post("/distributions/<int:distribution_id>/inscriptions")
def sign_up(distribution_id: int) -> Response | tuple[str, int]:
    """Sign a volunteer up, or show the form again with what to fix."""
    typed = {
        name: request.form.get(name, "").strip()
        for name in ("first_name", "last_name", "email", "arrival_time")
    }
    errors = _errors(typed)
    with database() as session:
        found = session.get(Distribution, distribution_id) or abort(404)
        if not errors:
            arrival_time = typed.get("arrival_time") or ""
            session.add(
                Signup(
                    distribution_id=found.id,
                    first_name=typed["first_name"],
                    last_name=typed["last_name"],
                    email=typed["email"].lower(),
                    arrival_time=arrival_time,
                )
            )
            try:
                session.commit()
            except IntegrityError:
                session.rollback()
                errors["email"] = "Cette adresse est déjà inscrite à cette distribution."
            else:
                page = url_for("pages.distribution", distribution_id=found.id, inscription="ok")
                return redirect(page, code=303)
        return render_template(
            "distribution.html", distribution=found, done=False, typed=typed, errors=errors
        ), 422


def _errors(typed: dict[str, str]) -> dict[str, str]:
    """Return what to fix in the form, by field."""
    errors = {}
    if not 0 < len(typed["first_name"]) <= NAME_CHARACTERS:
        errors["first_name"] = "Écrivez votre prénom, en 60 caractères au plus."
    if not 0 < len(typed["last_name"]) <= NAME_CHARACTERS:
        errors["last_name"] = "Écrivez votre nom, en 60 caractères au plus."
    if len(typed["email"]) > EMAIL_CHARACTERS or not EMAIL.fullmatch(typed["email"]):
        errors["email"] = "Écrivez une adresse e-mail complète, comme nom@exemple.fr."
    if typed["arrival_time"] and not TIME.fullmatch(typed["arrival_time"]):
        errors["arrival_time"] = "Écrivez une heure valide, comme 17:30."
    return errors


@pages.app_errorhandler(404)
def not_found(_: Exception) -> tuple[str, int]:
    """Show the page of what does not exist."""
    return render_template("not_found.html"), 404


def _normalize(s: str) -> str:
    return unicodedata.normalize("NFKD", s.casefold()).encode("ascii", "ignore").decode("ascii")


@pages.get("/benevoles")
def volunteers() -> str:
    """Show the list of volunteers and how many distributions they signed up for."""
    with database() as session:
        signups = session.scalars(select(Signup)).all()
        counts: dict[str, dict] = {}
        for s in signups:
            if s.email not in counts:
                counts[s.email] = {
                    "first_name": s.first_name,
                    "last_name": s.last_name,
                    "count": 0,
                }
            counts[s.email]["count"] += 1

        volunteers_list = []
        for _, data in counts.items():
            volunteers_list.append(
                {
                    "name": f"{data['first_name']} {data['last_name'][0].upper()}.",
                    "count": data["count"],
                    "first_name_raw": data["first_name"],
                }
            )
        volunteers_list.sort(key=lambda x: _normalize(x["first_name_raw"]))
        return render_template("volunteers.html", volunteers=volunteers_list)
