from flask import (
    Blueprint,
    send_file,
    session,
    redirect,
    url_for
)

from database.models import InvoiceHeader
from services.pdf_service import generate_invoice_pdf

pdf_bp = Blueprint(
    "pdf_bp",
    __name__
)


@pdf_bp.route("/download_pdf/<int:invoice_id>")
def download_pdf(invoice_id):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    invoice = InvoiceHeader.query.get_or_404(invoice_id)

    filepath = generate_invoice_pdf(invoice)

    return send_file(
        filepath,
        as_attachment=True
    )