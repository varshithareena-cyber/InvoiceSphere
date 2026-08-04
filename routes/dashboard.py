from flask import Blueprint, render_template, redirect, url_for, session
from sqlalchemy import func

from database.db import db
from database.models import (
    Invoice,
    Customer,
    Vendor,
    InvoiceHeader
)

dashboard_bp = Blueprint("dashboard_bp", __name__)


@dashboard_bp.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    # =========================
    # Dashboard Statistics
    # =========================

    total = Invoice.query.count()

    approved = Invoice.query.filter_by(
        Status="Approved"
    ).count()

    pending = Invoice.query.filter_by(
        Status="Pending"
    ).count()

    rejected = Invoice.query.filter_by(
        Status="Rejected"
    ).count()

    customers = Customer.query.count()

    vendors = Vendor.query.count()

    generated = InvoiceHeader.query.count()

    # =========================
    # Total Revenue
    # =========================

    revenue = db.session.query(
        func.sum(InvoiceHeader.GrandTotal)
    ).scalar()

    if revenue is None:
        revenue = 0

    # =========================
    # Render Dashboard
    # =========================

    return render_template(

        "dashboard.html",

        username=session["user"],

        role=session["role"],

        total=total,

        approved=approved,

        pending=pending,

        rejected=rejected,

        customers=customers,

        vendors=vendors,

        generated=generated,

        revenue=revenue

    )