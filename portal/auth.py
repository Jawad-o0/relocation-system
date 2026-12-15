from functools import wraps
import re
import sqlite3
import click
from flask import Blueprint, abort, g, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from .db import get_db

bp = Blueprint("auth", __name__)


@bp.before_app_request
def load_user():
    user_id = session.get("user_id")
    g.user = get_db().execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone() if user_id else None


def require_role(role):
    def decorate(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if g.user is None:
                return redirect(url_for("auth.login"))
            if g.user["role"] != role:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorate


@bp.route("/signup", methods=["GET", "POST"])
def signup():
    error = None
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email) or len(email) > 254:
            error = "Enter a valid email address."
        elif not 8 <= len(password) <= 128:
            error = "Use a password between 8 and 128 characters."
        else:
            try:
                get_db().execute("INSERT INTO users (email,password_hash,role) VALUES (?,?,'customer')", (email, generate_password_hash(password)))
                get_db().commit()
                return redirect(url_for("auth.login"))
            except sqlite3.IntegrityError:
                error = "This email is already registered."
    return render_template("auth.html", signup=True, error=error)


@bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = get_db().execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if len(password) <= 128 and user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            return redirect(url_for(user["role"] + ".dashboard"))
        error = "Email or password is incorrect."
    return render_template("auth.html", signup=False, error=error)


@bp.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))


@bp.cli.command("create-staff")
@click.option("--email", prompt=True)
@click.option("--role", type=click.Choice(["owner", "reviewer"]), prompt=True)
@click.password_option()
def create_staff(email, role, password):
    email = email.strip().lower()
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email) or len(email) > 254 or not 8 <= len(password) <= 128:
        raise click.ClickException("Enter a valid email and an 8–128 character password.")
    try:
        get_db().execute("INSERT INTO users (email,password_hash,role) VALUES (?,?,?)", (email, generate_password_hash(password), role))
        get_db().commit()
    except sqlite3.IntegrityError:
        raise click.ClickException("Email already exists; no account changed.")
    click.echo("Staff account created.")
