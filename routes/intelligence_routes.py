from flask import (
    Blueprint,
    render_template,
    session,
    redirect,
    url_for
)

from services.intelligence_service import (
    get_all_invoices,
    find_similar_invoices
)


intelligence_bp = Blueprint(
    "intelligence_bp",
    __name__
)


@intelligence_bp.route("/intelligence")
def intelligence():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    invoices = get_all_invoices()

    return render_template(
        "intelligence.html",
        invoices=invoices
    )


@intelligence_bp.route(
    "/intelligence/analyze/<int:invoice_id>"
)
def analyze_invoice(invoice_id):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    current_invoice, similar_invoices = find_similar_invoices(
        invoice_id
    )

    return render_template(
        "invoice_comparison.html",
        current_invoice=current_invoice,
        similar_invoices=similar_invoices
    )
