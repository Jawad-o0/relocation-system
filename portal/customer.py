from flask import Blueprint, g, render_template
from .auth import require_role
from .db import get_db

bp = Blueprint("customer", __name__, url_prefix="/customer")

@bp.get("/")
@require_role("customer")
def dashboard():
    counts = get_db().execute("SELECT COUNT(*) AS total, SUM(status='Released') AS completed FROM applications WHERE customer_id=?", (g.user["id"],)).fetchone()
    return render_template("customer/dashboard.html", counts=counts)
