"""Owner scoring settings and simulated payment confirmation."""
from datetime import datetime, timezone

from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from .db import get_db
from .auth import require_role
from . import owner_rules

bp = Blueprint("owner", __name__, url_prefix="/owner")
OWNER_DASHBOARD_ENDPOINT = "owner.dashboard"


def load_rules(db):
    return db.execute(
        "SELECT id, destination, education_weight, experience_weight, language_weight "
        "FROM scoring_rules ORDER BY destination"
    ).fetchall()


def owner_applications(db):
    """Rows for the Owner dashboard payment table (drafts are not shown)."""
    return db.execute(
        "SELECT id, full_name, status, payment_status, payment_reference, "
        "payment_confirmed_at FROM applications WHERE status != 'Draft' ORDER BY id"
    ).fetchall()


@bp.route("/scoring", methods=("GET", "POST"))
@require_role("owner")
def scoring():
    db = get_db()
    rules = load_rules(db)
    errors = {}
    submitted = None

    if request.method == "POST":
        # Rule IDs come from the database, never from the browser.
        clean, errors = owner_rules.validate_weights([r["id"] for r in rules], request.form)
        if len(rules) < 3:
            errors["form"] = "Run seed-scoring to configure at least three destinations before saving."
        if errors:
            submitted = request.form
            flash("Settings were NOT saved. Fix the marked fields.", "error")
        else:
            with db:  # commits on success, rolls back on error
                for rule_id, w in clean.items():
                    db.execute(
                        "UPDATE scoring_rules SET education_weight = ?, "
                        "experience_weight = ?, language_weight = ? WHERE id = ?",
                        (w["education"], w["experience"], w["language"], rule_id),
                    )
            flash("Scoring weights saved. Existing reports keep their saved weights.", "success")
            return redirect(url_for("owner.scoring"))

    return render_template(
        "owner/scoring.html",
        rules=rules, errors=errors, submitted=submitted, field_name=owner_rules.field_name,
    )


@bp.post("/applications/<int:application_id>/payment")
@require_role("owner")
def confirm_payment(application_id):
    reference, error = owner_rules.validate_payment_reference(request.form.get("payment_reference"))
    if error:
        flash(error, "error")
        return redirect(url_for(OWNER_DASHBOARD_ENDPOINT))

    db = get_db()
    row = db.execute(
        "SELECT status, payment_status FROM applications WHERE id = ?", (application_id,)
    ).fetchone()
    if row is None:
        abort(404)
    if row["payment_status"] == "Confirmed":
        flash("Payment was already confirmed. Nothing was changed.", "info")
        return redirect(url_for(OWNER_DASHBOARD_ENDPOINT))
    if row["status"] != "Submitted":
        flash("Only a Submitted application can have its payment confirmed.", "error")
        return redirect(url_for(OWNER_DASHBOARD_ENDPOINT))

    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with db:
        # The WHERE clause re-checks state so a double click cannot overwrite a record.
        cur = db.execute(
            "UPDATE applications SET payment_status = 'Confirmed', payment_reference = ?, "
            "payment_confirmed_by = ?, payment_confirmed_at = ? "
            "WHERE id = ? AND status = 'Submitted' AND payment_status = 'Pending'",
            (reference, g.user["id"], now, application_id),
        )
    if cur.rowcount == 1:
        flash(f"Simulated payment confirmed for application {application_id}.", "success")
    else:
        flash("Payment could not be confirmed (state changed). Refresh and check.", "error")
    return redirect(url_for(OWNER_DASHBOARD_ENDPOINT))


@bp.get("/")
@require_role("owner")
def dashboard():
    db = get_db()
    counts = db.execute("SELECT COUNT(*) AS total, SUM(status='Released') AS completed, SUM(status IN ('Submitted','Under review')) AS in_process FROM applications").fetchone()
    return render_template("owner/dashboard.html", counts=counts, applications=owner_applications(db))


@bp.cli.command("seed-scoring")
def seed_scoring():
    """Add missing classroom destinations without overwriting Owner settings."""
    import click
    db = get_db()
    with db:
        for destination, education, experience, language in [
            ("Canada", 40, 30, 30), ("Australia", 30, 40, 30),
            ("Germany", 40, 40, 20), ("New Zealand", 30, 30, 40),
        ]:
            db.execute("INSERT INTO scoring_rules (destination,pathway,education_weight,experience_weight,language_weight) VALUES (?,?,?,?,?) ON CONFLICT(destination) DO NOTHING",
                       (destination, "Skilled-work pathway (demo)", education, experience, language))
    click.echo("Classroom destinations ready; existing weights preserved.")
