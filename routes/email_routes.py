from flask import (
    Blueprint,
    redirect,
    url_for,
    session,
    flash
)

from database.models import (
    InvoiceHeader,
    Customer
)

from services.pdf_service import generate_invoice_pdf
from services.email_service import send_invoice_email

email_bp = Blueprint(
    "email_bp",
    __name__
)


@email_bp.route("/send_invoice/<int:invoice_id>")
def send_invoice(invoice_id):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    try:

        invoice = InvoiceHeader.query.get_or_404(invoice_id)

        customer = Customer.query.get(invoice.CustomerID)

        if not customer or not customer.Email:

            flash(
                "Customer email not found.",
                "danger"
            )

            return redirect(
                url_for(
                    "view_invoice_bp.view_invoice",
                    invoice_id=invoice_id
                )
            )

        pdf_path = generate_invoice_pdf(invoice)

        send_invoice_email(
            customer.Email,
            invoice.InvoiceNumber,
            pdf_path
        )

        flash(
            "Invoice emailed successfully!",
            "success"
        )

    except Exception as e:

        flash(
            f"Email Error: {str(e)}",
            "danger"
        )

        print("EMAIL ERROR:", e)

    return redirect(
        url_for(
            "view_invoice_bp.view_invoice",
            invoice_id=invoice_id
        )
    )