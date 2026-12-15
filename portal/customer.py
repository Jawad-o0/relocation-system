import json
import os
import uuid
from flask import Blueprint, abort, current_app, g, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename
from .auth import require_role
from .db import get_db

bp = Blueprint("customer", __name__, url_prefix="/customer")

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB


def is_valid_pdf(file_storage):
    if not file_storage or not file_storage.filename:
        return False
    if not file_storage.filename.lower().endswith(".pdf"):
        return False
    header = file_storage.read(5)
    file_storage.seek(0, os.SEEK_END)
    size = file_storage.tell()
    file_storage.seek(0)
    return header == b"%PDF-" and 0 < size <= MAX_FILE_SIZE


@bp.get("/")
@require_role("customer")
def dashboard():
    db = get_db()
    counts = db.execute(
        "SELECT COUNT(*) AS total, SUM(status='Released') AS completed FROM applications WHERE customer_id=?",
        (g.user["id"],),
    ).fetchone()
    applications = db.execute(
        "SELECT * FROM applications WHERE customer_id=? ORDER BY id DESC",
        (g.user["id"],),
    ).fetchall()
    return render_template("customer/dashboard.html", counts=counts, applications=applications)


@bp.route("/applications/new", methods=["GET", "POST"])
@require_role("customer")
def new_application():
    error = None
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        education = request.form.get("education", "").strip()
        language_level = request.form.get("language_level", "").strip()
        exp_raw = request.form.get("experience_years", "0").strip()

        try:
            experience_years = int(exp_raw) if exp_raw != "" else 0
            if not (0 <= experience_years <= 60):
                raise ValueError
        except ValueError:
            error = "Experience years must be a whole number between 0 and 60."
            return render_template("customer/application_form.html", app_data=request.form, documents=[], error=error)

        if not full_name:
            error = "Full name is required to create a draft."
            return render_template("customer/application_form.html", app_data=request.form, documents=[], error=error)

        db = get_db()
        cur = db.execute(
            """INSERT INTO applications (customer_id, full_name, education, experience_years, language_level, status, payment_status)
               VALUES (?, ?, ?, ?, ?, 'Draft', 'Pending')""",
            (g.user["id"], full_name, education, experience_years, language_level),
        )
        app_id = cur.lastrowid

        uploaded = request.files.get("document")
        if uploaded and uploaded.filename:
            if not is_valid_pdf(uploaded):
                db.commit()
                return redirect(url_for("customer.edit_application", app_id=app_id, msg="Draft saved, but file rejected (only PDF up to 5 MB allowed)."))
            original_name = secure_filename(uploaded.filename)
            stored_name = f"{uuid.uuid4().hex}.pdf"
            upload_dir = os.path.join(current_app.instance_path, "uploads")
            os.makedirs(upload_dir, exist_ok=True)
            uploaded.save(os.path.join(upload_dir, stored_name))
            db.execute(
                "INSERT INTO documents (application_id, original_name, stored_name) VALUES (?, ?, ?)",
                (app_id, original_name, stored_name),
            )

        db.commit()
        return redirect(url_for("customer.edit_application", app_id=app_id, msg="Draft saved successfully."))

    return render_template("customer/application_form.html", app_data={}, documents=[], error=error)


@bp.route("/applications/<int:app_id>", methods=["GET", "POST"])
@require_role("customer")
def edit_application(app_id):
    db = get_db()
    app_row = db.execute("SELECT * FROM applications WHERE id=?", (app_id,)).fetchone()

    # Ownership check (FR-03)
    if app_row is None or app_row["customer_id"] != g.user["id"]:
        abort(403)

    documents = db.execute("SELECT * FROM documents WHERE application_id=?", (app_id,)).fetchall()
    error = None
    msg = request.args.get("msg")

    if request.method == "POST":
        if app_row["status"] != "Draft":
            error = "Submitted applications are locked and cannot be edited."
            return render_template("customer/application_form.html", app_data=app_row, documents=documents, error=error)

        full_name = request.form.get("full_name", "").strip()
        education = request.form.get("education", "").strip()
        language_level = request.form.get("language_level", "").strip()
        exp_raw = request.form.get("experience_years", "0").strip()

        try:
            experience_years = int(exp_raw) if exp_raw != "" else 0
            if not (0 <= experience_years <= 60):
                raise ValueError
        except ValueError:
            error = "Experience years must be a whole number between 0 and 60."
            return render_template("customer/application_form.html", app_data=app_row, documents=documents, error=error)

        db.execute(
            """UPDATE applications
               SET full_name=?, education=?, experience_years=?, language_level=?
               WHERE id=?""",
            (full_name, education, experience_years, language_level, app_id),
        )

        uploaded = request.files.get("document")
        if uploaded and uploaded.filename:
            if not is_valid_pdf(uploaded):
                db.commit()
                return redirect(url_for("customer.edit_application", app_id=app_id, msg="Profile saved, but file rejected: only valid PDFs up to 5 MB are allowed."))
            original_name = secure_filename(uploaded.filename)
            stored_name = f"{uuid.uuid4().hex}.pdf"
            upload_dir = os.path.join(current_app.instance_path, "uploads")
            os.makedirs(upload_dir, exist_ok=True)
            uploaded.save(os.path.join(upload_dir, stored_name))
            db.execute(
                "INSERT INTO documents (application_id, original_name, stored_name) VALUES (?, ?, ?)",
                (app_id, original_name, stored_name),
            )

        db.commit()
        return redirect(url_for("customer.edit_application", app_id=app_id, msg="Draft updated successfully."))

    return render_template("customer/application_form.html", app_data=app_row, documents=documents, error=error, msg=msg)


@bp.post("/applications/<int:app_id>/submit")
@require_role("customer")
def submit_application(app_id):
    db = get_db()
    app_row = db.execute("SELECT * FROM applications WHERE id=?", (app_id,)).fetchone()

    if app_row is None or app_row["customer_id"] != g.user["id"]:
        abort(403)

    if app_row["status"] != "Draft":
        return redirect(url_for("customer.edit_application", app_id=app_id, msg="Application is already submitted."))

    docs = db.execute("SELECT id FROM documents WHERE application_id=?", (app_id,)).fetchall()
    if (
        not app_row["full_name"].strip()
        or not app_row["education"].strip()
        or not app_row["language_level"].strip()
        or len(docs) == 0
    ):
        return redirect(
            url_for(
                "customer.edit_application",
                app_id=app_id,
                msg="Error: Complete all profile fields and upload at least one PDF before submitting.",
            )
        )

    db.execute("UPDATE applications SET status='Submitted' WHERE id=?", (app_id,))
    db.commit()
    return redirect(url_for("customer.edit_application", app_id=app_id, msg="Application submitted and locked! Please wait for payment confirmation."))


@bp.get("/applications/<int:app_id>/report")
@require_role("customer")
def view_report(app_id):
    db = get_db()
    app_row = db.execute("SELECT * FROM applications WHERE id=?", (app_id,)).fetchone()

    if app_row is None or app_row["customer_id"] != g.user["id"]:
        abort(403)

    if app_row["status"] != "Released":
        return redirect(url_for("customer.dashboard"))

    assessment = db.execute("SELECT assessments.*, users.email AS reviewer_email FROM assessments JOIN users ON users.id=assessments.reviewer_id WHERE application_id=?", (app_id,)).fetchone()
    recommendations = []
    if assessment and assessment["recommendations"]:
        try:
            recommendations = json.loads(assessment["recommendations"])
        except Exception:
            recommendations = []

    return render_template(
        "customer/report.html",
        app_data=app_row,
        assessment=assessment,
        recommendations=recommendations,
    )