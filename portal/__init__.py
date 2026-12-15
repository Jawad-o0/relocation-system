from pathlib import Path
import secrets
import hmac
from flask import Flask, abort, request, session
from . import db, auth, customer, owner, reviewer, documents


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    Path(app.instance_path).mkdir(exist_ok=True)
    app.config.update(DATABASE=str(Path(app.instance_path) / "portal.sqlite"),
                      SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
                      MAX_CONTENT_LENGTH=5 * 1024 * 1024)
    if test_config:
        app.config.update(test_config)
    if not app.config.get("SECRET_KEY"):
        key = Path(app.instance_path) / "session.key"
        if not key.exists():
            key.write_text(secrets.token_hex(32))
            key.chmod(0o600)
        app.config["SECRET_KEY"] = key.read_text().strip()
    # shortcut: HTTP cookies are for localhost only; enable HTTPS/Secure before deployment.
    db.init_app(app)
    for module in (auth, customer, owner, reviewer, documents):
        app.register_blueprint(module.bp)

    @app.before_request
    def protect_forms():
        session.setdefault("csrf", secrets.token_hex(32))
        if request.method == "POST":
            supplied = request.form.get("csrf", "")
            if not hmac.compare_digest(supplied, session["csrf"]):
                abort(400, "Form expired. Reload the page and try again.")

    @app.get("/")
    def index():
        from flask import redirect, url_for, g
        if g.user:
            return redirect(url_for(g.user["role"] + ".dashboard"))
        return redirect(url_for("auth.login"))
    return app
