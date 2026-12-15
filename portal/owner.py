from flask import Blueprint, g, render_template
from .auth import require_role
from .db import get_db

bp = Blueprint("owner", __name__, url_prefix="/owner")

@bp.get("/")
@require_role("owner")
def dashboard():
    counts = get_db().execute("SELECT COUNT(*) AS total, SUM(status='Released') AS completed FROM applications").fetchone()
    return render_template("owner/dashboard.html", counts=counts)
