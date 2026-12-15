"""Protected access to private application PDFs."""
from pathlib import Path
from flask import Blueprint, abort, current_app, g, redirect, send_from_directory, url_for
from .db import get_db

bp = Blueprint("documents", __name__)

@bp.get("/documents/<int:doc_id>")
def view_document(doc_id):
    if g.user is None:
        return redirect(url_for("auth.login"))
    row = get_db().execute(
        "SELECT d.original_name, d.stored_name, a.customer_id, a.status, a.payment_status "
        "FROM documents d JOIN applications a ON a.id=d.application_id WHERE d.id=?",
        (doc_id,),
    ).fetchone()
    if row is None:
        abort(404)
    customer = g.user["role"] == "customer" and row["customer_id"] == g.user["id"]
    reviewer = (g.user["role"] == "reviewer" and row["status"] in ("Submitted", "Under review", "Released")
                and row["payment_status"] == "Confirmed")
    if not (customer or reviewer):
        abort(404)
    response = send_from_directory(
        Path(current_app.instance_path) / "uploads", row["stored_name"],
        mimetype="application/pdf", download_name=row["original_name"], conditional=False,
    )
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "private, no-store"
    return response
