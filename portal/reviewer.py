from flask import Blueprint, g, render_template
from .auth import require_role
from .db import get_db

bp = Blueprint("reviewer", __name__, url_prefix="/reviewer")

@bp.get("/")
@require_role("reviewer")
def dashboard():
    counts = get_db().execute("SELECT COUNT(*) AS total, SUM(status='Released') AS completed FROM applications WHERE status != 'Draft'").fetchone()
    return render_template("reviewer/dashboard.html", counts=counts)
