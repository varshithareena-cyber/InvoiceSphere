from flask import (
    Blueprint,
    render_template,
    session,
    redirect,
    url_for
)

from services.view_invoice_service import (
    get_invoice,
    mark_invoice_paid,
    approve_invoice,
    reject_invoice
)

view_invoice_bp = Blueprint(
    "view_invoice_bp",
    __name__
)


@view_invoice_bp.route("/view_invoice/<int:invoice_id>")
def view_invoice(invoice_id):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    invoice = get_invoice(invoice_id)

    return render_template(
        "view_invoice.html",
        invoice=invoice
    )


@view_invoice_bp.route("/approve_invoice/<int:invoice_id>")
def approve_invoice_route(invoice_id):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    approve_invoice(invoice_id)

    return redirect(
        url_for(
            "view_invoice_bp.view_invoice",
            invoice_id=invoice_id
        )
    )


@view_invoice_bp.route("/reject_invoice/<int:invoice_id>")
def reject_invoice_route(invoice_id):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    reject_invoice(invoice_id)

    return redirect(
        url_for(
            "view_invoice_bp.view_invoice",
            invoice_id=invoice_id
        )
    )


@view_invoice_bp.route("/mark_paid/<int:invoice_id>")
def mark_paid(invoice_id):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    mark_invoice_paid(invoice_id)

    return redirect(
        url_for(
            "view_invoice_bp.view_invoice",
            invoice_id=invoice_id
        )
    )
