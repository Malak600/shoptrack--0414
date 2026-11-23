"""Home page: sends each user to the right starting page."""
from flask import Blueprint, g, redirect, url_for

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    """Not signed in: go to sign-in. Owner: dashboard. Staff: sales."""
    if g.user is None:
        return redirect(url_for("auth.login"))
    return redirect(url_for("dashboard.index" if g.user.is_owner else "sales.index"))
