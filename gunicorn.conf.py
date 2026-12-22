"""How the server runs: `gunicorn` reads this file by itself. `PORT` names its port."""

import os

wsgi_app = "paniers:create_app()"
# Every network interface: a preview reaches the site from outside its container.
bind = f"0.0.0.0:{os.environ.get('PORT', '8000')}"
workers = 1
threads = 4
