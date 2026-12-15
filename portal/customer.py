import json
import os
import uuid
from flask import Blueprint, abort, current_app, g, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename
from .auth import require_role
from .db import get_db

@bp.get("/applications/<int:app_id>/report")
@require_role("customer")
def view_report(app_id):
    db = get_db()
    app_row = db.execute("SELECT * FROM applications WHERE id=?", (app_id,)).fetchone()

    if app_row is None or app_row["customer_id"] != g.user["id"]:
        abort(403)

    if app_row["status"] != "Released":
        abort(403)

    assessment = db.execute(
        """SELECT a.*, u.email AS reviewer_email
           FROM assessments a
           LEFT JOIN users u ON u.id = a.reviewer_id
           WHERE a.application_id=?""",
        (app_id,),
    ).fetchone()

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
