"""The web site of a vegetable basket association: its distributions and their volunteers."""

from flask import Flask, Response

from paniers import format as writing
from paniers.database import connect
from paniers.pages import pages


def create_app() -> Flask:
    """Return the site, on the database that `DATABASE_URL` names."""
    app = Flask(__name__)
    # A page's HTML is read again once changed: `gunicorn --reload` watches the Python files alone.
    app.config["TEMPLATES_AUTO_RELOAD"] = True
    app.config["MAX_CONTENT_LENGTH"] = 10_000
    app.extensions["database"] = connect()
    app.add_template_filter(writing.day_in_words)
    app.add_template_filter(writing.public_name)
    app.register_blueprint(pages)

    @app.after_request
    def protect(response: Response) -> Response:
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "same-origin"
        return response

    return app
