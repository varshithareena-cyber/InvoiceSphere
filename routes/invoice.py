from flask import (
    Blueprint,
    render_template,
    request,
    session,
    redirect,
    url_for
)

from services.invoice_service import (
    search_invoices,
    search_invoices_by_status,
    get_all_invoices
)


invoice_bp = Blueprint("invoice_bp", __name__)


@invoice_bp.route("/search", methods=["GET", "POST"])
def search():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    invoice_number = ""
    status = ""
    invoices = []

    # ==========================
    # POST - Invoice Number Search
    # ==========================

    if request.method == "POST":

        invoice_number = request.form.get(
            "invoice_number",
            ""
        ).strip()

        if invoice_number:
            invoices = search_invoices(invoice_number)

    # ==========================
    # GET - Dashboard Card Search
    # ==========================

    elif request.method == "GET":

        status = request.args.get(
            "status",
            ""
        ).strip()

        invoice_number = request.args.get(
            "invoice_number",
            ""
        ).strip()

        # Total Invoices
        if status == "All":
            invoices = get_all_invoices()

        # Approved / Pending / Rejected
        elif status:
            invoices = search_invoices_by_status(status)

        # Top Invoice
        elif invoice_number:
            invoices = search_invoices(invoice_number)

    return render_template(
        "search.html",
        invoices=invoices,
        invoice_number=invoice_number,
        status=status
    )
