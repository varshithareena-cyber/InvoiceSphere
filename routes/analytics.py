from flask import Blueprint, render_template, session, redirect, url_for

from services.analytics_service import get_dashboard_analytics

analytics_bp = Blueprint("analytics_bp", __name__)


@analytics_bp.route("/analytics")
def analytics():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    data = get_dashboard_analytics()

    return render_template(
        "analytics.html",
        data=data
    )