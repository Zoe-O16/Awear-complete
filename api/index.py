"""
Entry point for the whole website (used by Vercel and for local testing).

    /            landing page            (site/)
    /tutorial    scraper setup tutorial  (README.md rendered as a page)
    /app/        improved Awear app      (App/)
    /original/   the 2025 version        (original/, code unchanged)

Run locally:  python api/index.py   then open http://127.0.0.1:5000
"""
import importlib
import os
import sys

from werkzeug.middleware.dispatcher import DispatcherMiddleware
from werkzeug.utils import redirect

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT, "App", "awear.db")

# Both apps read the bundled SQLite file, opened read-only (Vercel's disk is read-only)
os.environ.setdefault("DATABASE_URL", f"sqlite:///file:{DB_PATH}?mode=ro&uri=true")

APP_MODULES = ["app", "models", "scores", "helpers"]


def load_flask_app(folder):
    """Import <folder>/app.py as its own app (both versions use the same module names)"""
    path = os.path.join(ROOT, folder)
    for name in APP_MODULES:
        sys.modules.pop(name, None)
    sys.path.insert(0, path)
    try:
        module = importlib.import_module("app")
    finally:
        sys.path.remove(path)
        for name in APP_MODULES:
            sys.modules.pop(name, None)
    return module.app


# --- Improved version -------------------------------------------------------
improved_app = load_flask_app("App")

# --- Original version -------------------------------------------------------
# The 2025 code stays as it was. Two things are adjusted from the outside only:
#  * Flask-Session (unused) would write session files to a read-only disk
#  * it reads brands.txt from the working directory, so run it from its folder
import flask_session  # noqa: E402

flask_session.Session = lambda app=None: None
os.chdir(os.path.join(ROOT, "original"))
original_flask_app = load_flask_app("original")


class PrefixLinks:
    """
    The original templates use absolute links like href="/search".
    When the app lives under /original, rewrite them in HTML and CSS responses.
    """

    def __init__(self, wsgi_app, prefix):
        self.wsgi_app = wsgi_app
        self.prefix = prefix

    def __call__(self, environ, start_response):
        captured = {}

        def capture(status, headers, exc_info=None):
            captured["status"], captured["headers"] = status, headers
            return lambda data: None

        body = b"".join(self.wsgi_app(environ, capture))
        headers = captured["headers"]
        content_type = dict((k.lower(), v) for k, v in headers).get("content-type", "")

        if content_type.startswith(("text/html", "text/css")):
            p = self.prefix.encode()
            for old in (b'="/', b"url('/"):
                body = body.replace(old, old + p[1:] + b"/")
            if content_type.startswith("text/html"):
                body = body.replace(b"</html>", OVERVIEW_BUTTON + b"</html>", 1)
            headers = [(k, v) for k, v in headers if k.lower() != "content-length"]
            headers.append(("Content-Length", str(len(body))))

        start_response(captured["status"], headers)
        return [body]


# Floating button back to the landing page (added outside the original code)
OVERVIEW_BUTTON = (
    b'<a href="/" style="position:fixed;right:20px;bottom:20px;z-index:50;background:#4C7958;'
    b'color:#FADDE9;text-decoration:none;font-weight:600;font-size:14px;padding:10px 18px;'
    b'border-radius:999px;box-shadow:0 6px 18px #2f3d3333;font-family:Quicksand,sans-serif">'
    b'\xe2\x86\x90 Awear overview</a>'
)

original_app = PrefixLinks(original_flask_app, "/original")

# --- Landing page and tutorial ----------------------------------------------
from flask import Flask, render_template  # noqa: E402
import markdown  # noqa: E402

site = Flask(
    __name__,
    template_folder=os.path.join(ROOT, "site", "templates"),
    static_folder=os.path.join(ROOT, "site", "static"),
    static_url_path="/site-static",
)


@site.route("/")
def landing():
    return render_template("landing.html")


@site.route("/tutorial")
def tutorial():
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        html = markdown.markdown(f.read(), extensions=["fenced_code", "tables", "toc"])
    return render_template("tutorial.html", content=html)


@site.errorhandler(404)
def not_found(e):
    from flask import request
    return f"Page not found: {request.environ.get('SCRIPT_NAME','')}{request.path}", 404


def add_trailing_slash(wsgi_app):
    """/app and /original without a slash would break relative links"""

    def wrapped(environ, start_response):
        if environ.get("PATH_INFO", "") == "":
            return redirect(environ.get("SCRIPT_NAME", "") + "/")(environ, start_response)
        return wsgi_app(environ, start_response)

    return wrapped


site.wsgi_app = DispatcherMiddleware(
    site.wsgi_app,
    {
        "/app": add_trailing_slash(improved_app),
        "/original": add_trailing_slash(original_app),
    },
)

# Vercel looks for a WSGI callable named "app"
app = site

if __name__ == "__main__":
    app.run(debug=False, port=int(os.getenv("PORT", 5000)))
