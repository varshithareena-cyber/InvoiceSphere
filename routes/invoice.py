from flask import (
    Blueprint,
    render_template,
    request,
    session,
    redirect,
    url_for,
    send_from_directory
)

import os

from services.invoice_service import search_invoices

invoice_bp = Blueprint("invoice_bp", __name__)


@invoice_bp.route("/search", methods=["GET", "POST"])
def search():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    invoice_number = request.args.get("invoice_number", "")
    vendor_name = ""
    company_code = ""
    status = request.args.get("status", "All")

    invoices = search_invoices(
        invoice_number,
        vendor_name,
        company_code,
        status
    )

    if request.method == "POST":

        invoice_number = request.form.get("invoice_number", "")
        vendor_name = request.form.get("vendor_name", "")
        company_code = request.form.get("company_code", "")
        status = request.form.get("status", "All")

        invoices = search_invoices(
            invoice_number,
            vendor_name,
            company_code,
            status
        )

    return render_template(
        "search.html",
        invoices=invoices,
        invoice_number=invoice_number,
        vendor_name=vendor_name,
        company_code=company_code,
        status=status
    )


@invoice_bp.route("/preview/<invoice_number>")
def preview(invoice_number):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    pdf_folder = os.path.join("static", "invoices")

    filename = invoice_number + ".pdf"

    return send_from_directory(
        pdf_folder,
        filename
    )