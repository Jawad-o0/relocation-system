"""Reviewer assessment and approval of a specific saved draft."""
import hashlib
import json
import re
from datetime import datetime, timezone
from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for
from .auth import require_role
from .db import get_db
from .scoring import rank_destinations

bp = Blueprint("reviewer", __name__, url_prefix="/reviewer")
CRITERIA = ("education", "experience", "language")
REVIEWABLE = ("Submitted", "Under review")


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def reason_field(destination):
    return "reason_" + hashlib.sha256(destination.encode()).hexdigest()


def load_application(db, app_id):
    row = db.execute("SELECT * FROM applications WHERE id=?", (app_id,)).fetchone()
    if row is None:
        abort(404)
    return row


def load_assessment(db, app_id):
    return db.execute("SELECT * FROM assessments WHERE application_id=?", (app_id,)).fetchone()


def load_rules(db):
    return [dict(row) for row in db.execute("SELECT destination,pathway,education_weight,experience_weight,language_weight FROM scoring_rules ORDER BY destination")]


def draft_token(application, assessment):
    return fingerprint({"application_id": application["id"], "status": application["status"],
                        "payment": application["payment_status"],
                        "assessment": dict(assessment) if assessment else None})


def require_editable(application, assessment):
    if application["payment_status"] != "Confirmed" or application["status"] not in REVIEWABLE:
        abort(409, "Only submitted, paid applications can be assessed. Released reports are locked.")
    if assessment and assessment["approved_at"] is not None:
        abort(409, "This report has already been approved and is locked.")


def require_current(application, assessment):
    if request.form.get("draft_token") != draft_token(application, assessment):
        abort(409, "This draft changed. Reload the assessment and review the current version before continuing.")


@bp.get("/")
@require_role("reviewer")
def dashboard():
    db = get_db()
    counts = db.execute("SELECT COUNT(*) AS total, SUM(status='Released') AS completed FROM applications WHERE status!='Draft'").fetchone()
    queue = db.execute("SELECT id,full_name,status,payment_status FROM applications WHERE payment_status='Confirmed' AND status IN ('Submitted','Under review') ORDER BY id").fetchall()
    return render_template("reviewer/dashboard.html", counts=counts, queue=queue)


@bp.get("/applications/<int:app_id>")
@require_role("reviewer")
def review(app_id):
    db = get_db()
    application = load_application(db, app_id)
    if application["status"] == "Draft" or application["payment_status"] != "Confirmed":
        abort(403, "The application must be submitted and paid before review.")
    assessment = load_assessment(db, app_id)
    documents = db.execute("SELECT id,original_name FROM documents WHERE application_id=? ORDER BY id", (app_id,)).fetchall()
    ranking = json.loads(assessment["recommendations"]) if assessment else []
    return render_template("reviewer/assessment.html", application=application, assessment=assessment,
        documents=documents, ranking=ranking, criteria=CRITERIA, reason_field=reason_field,
        draft_token=draft_token(application, assessment), rules_token=fingerprint(load_rules(db)),
        locked=application["status"] == "Released")


@bp.post("/applications/<int:app_id>/save")
@require_role("reviewer")
def save_draft(app_id):
    db = get_db()
    # Lock before reading: the checks and writes refer to the same database state.
    with db:
        db.execute("BEGIN IMMEDIATE")
        application = load_application(db, app_id)
        assessment = load_assessment(db, app_id)
        require_editable(application, assessment)
        require_current(application, assessment)
        rules = load_rules(db)
        if request.form.get("rules_token") != fingerprint(rules):
            abort(409, "Scoring settings changed. Reload, recalculate and check the recommendations.")
        ratings = {}
        for criterion in CRITERIA:
            raw = request.form.get(criterion + "_rating", "").strip()
            if not re.fullmatch(r"[0-5]", raw):
                abort(400, "Each rating must be a whole number from 0 to 5.")
            ratings[criterion] = int(raw)
        notes = [request.form.get(name, "").strip() for name in ("validation_notes", "research_notes")]
        if any(len(note) > 5000 for note in notes):
            abort(400, "Each notes field must be at most 5000 characters.")
        if not db.execute("SELECT 1 FROM documents WHERE application_id=?", (app_id,)).fetchone():
            abort(400, "Supporting evidence is required before assessment.")
        try:
            ranking = rank_destinations(ratings, rules)
        except ValueError as error:
            abort(400, str(error))
        for item in ranking:
            # A reason follows its destination even if the rank changes.
            item["reason"] = request.form.get(reason_field(item["destination"]), "").strip()
            if len(item["reason"]) > 500:
                abort(400, "Each recommendation reason must be at most 500 characters.")
        values = (g.user["id"], ratings["education"], ratings["experience"], ratings["language"],
                  *notes, json.dumps(rules), json.dumps(ranking), app_id)
        if assessment is None:
            db.execute("INSERT INTO assessments (reviewer_id,education_rating,experience_rating,language_rating,validation_notes,research_notes,rule_snapshot,recommendations,application_id) VALUES (?,?,?,?,?,?,?,?,?)", values)
        else:
            db.execute("UPDATE assessments SET reviewer_id=?,education_rating=?,experience_rating=?,language_rating=?,validation_notes=?,research_notes=?,rule_snapshot=?,recommendations=? WHERE application_id=? AND approved_at IS NULL", values)
        db.execute("UPDATE applications SET status='Under review' WHERE id=?", (app_id,))
    flash("Draft saved. Check the calculated destinations, add their reasons and save again before release.")
    return redirect(url_for("reviewer.review", app_id=app_id))


@bp.post("/applications/<int:app_id>/release")
@require_role("reviewer")
def release(app_id):
    db = get_db()
    with db:
        db.execute("BEGIN IMMEDIATE")
        application = load_application(db, app_id)
        assessment = load_assessment(db, app_id)
        require_editable(application, assessment)
        require_current(application, assessment)
        if application["status"] != "Under review" or assessment is None:
            abort(400, "Save a draft assessment before releasing the report.")
        if not assessment["validation_notes"].strip() or not assessment["research_notes"].strip():
            abort(400, "Validation and research notes are required before release.")
        if not db.execute("SELECT 1 FROM documents WHERE application_id=?", (app_id,)).fetchone():
            abort(400, "Supporting evidence is missing.")
        try:
            recs = json.loads(assessment["recommendations"])
            rules = json.loads(assessment["rule_snapshot"])
            expected = rank_destinations({k: assessment[k + "_rating"] for k in CRITERIA}, rules)
            if len(recs) != 3 or len({r["destination"] for r in recs}) != 3:
                raise ValueError
            for actual, calculated in zip(recs, expected):
                if any(actual[k] != calculated[k] for k in ("destination", "pathway", "score")) or not actual.get("reason", "").strip():
                    raise ValueError
        except (ValueError, TypeError, KeyError, AttributeError):
            abort(400, "Save three valid recommendations with reasons before releasing.")
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        db.execute("UPDATE assessments SET approved_at=?,reviewer_id=? WHERE application_id=?", (now, g.user["id"], app_id))
        db.execute("UPDATE applications SET status='Released' WHERE id=?", (app_id,))
    flash("Report approved and released. The saved report is now locked.")
    return redirect(url_for("reviewer.review", app_id=app_id))
