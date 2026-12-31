from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from datetime import date

from services.invoice_generation_service import (
    generate_invoice_number,
    get_customers,
    get_vendors,
    save_invoice_header
)


invoice_generation_bp = Blueprint(
    "invoice_generation_bp",
    __name__
)


@invoice_generation_bp.route(
    "/generate_invoice",
    methods=["GET", "POST"]
)
def generate_invoice():

    if "user" not in session:
        return redirect(
            url_for("auth_bp.login")
        )

    invoice_number = generate_invoice_number()

    customers = get_customers()

    vendors = get_vendors()

    if request.method == "POST":

        data = {

            "InvoiceNumber": request.form["InvoiceNumber"],

            "CustomerID": request.form["CustomerID"],

            "VendorID": request.form["VendorID"],

            "InvoiceDate": request.form["InvoiceDate"],

            "SubTotal": request.form["SubTotal"],

            "GSTAmount": request.form["GSTAmount"],

            "GrandTotal": request.form["GrandTotal"]

        }

        result = save_invoice_header(data)

        if not result["success"]:

            duplicate = result["duplicate"]

            flash(
                f"Duplicate Invoice Detected! "
                f"Invoice {duplicate.InvoiceNumber} already exists "
                f"with the same customer, vendor and total amount.",
                "danger"
            )

            return redirect(
                url_for(
                    "invoice_generation_bp.generate_invoice"
                )
            )

        flash(
            "Invoice generated successfully!",
            "success"
        )

        return redirect(
            url_for(
                "invoice_generation_bp.generate_invoice"
            )
        )

    return render_template(

        "generate_invoice.html",

        invoice_number=invoice_number,

        today=date.today(),

        customers=customers,

        vendors=vendors

    )
