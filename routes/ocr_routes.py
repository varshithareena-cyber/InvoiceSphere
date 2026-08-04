from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

import os

from database.models import Customer, Vendor
from services.ocr_service import extract_invoice_details
from services.ocr_save_service import save_ocr_invoice

ocr_bp = Blueprint(
    "ocr_bp",
    __name__
)

UPLOAD_FOLDER = "static/uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==========================
# OCR Upload
# ==========================

@ocr_bp.route("/ocr_upload", methods=["GET", "POST"])
def ocr_upload():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    customers = Customer.query.order_by(
        Customer.CustomerName
    ).all()

    vendors = Vendor.query.order_by(
        Vendor.VendorName
    ).all()

    invoice = None
    image = None

    if request.method == "POST":

        if "invoice" not in request.files:

            flash(
                "Please select a file.",
                "danger"
            )

            return redirect(request.url)

        file = request.files["invoice"]

        if file.filename == "":

            flash(
                "Please choose a file.",
                "danger"
            )

            return redirect(request.url)

        filepath = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        file.save(filepath)

        invoice = extract_invoice_details(filepath)

        image = filepath

        flash(
            "Invoice uploaded successfully!",
            "success"
        )

    return render_template(
        "ocr_upload.html",
        invoice=invoice,
        image=image,
        customers=customers,
        vendors=vendors
    )


# ==========================
# Save OCR Invoice
# ==========================

@ocr_bp.route("/save_ocr_invoice", methods=["POST"])
def save_invoice():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    data = {

        "invoice_number": request.form["invoice_number"],

        "invoice_date": request.form["invoice_date"],

        "customer": request.form["customer"],

        "vendor": request.form["vendor"],

        "gst": request.form["gst"],

        "grand_total": request.form["grand_total"]

    }

    save_ocr_invoice(data)

    flash(
        "Invoice saved successfully!",
        "success"
    )

    return redirect(
        url_for(
            "generated_invoice_bp.generated_invoices"
        )
    )