from datetime import datetime

from database.db import db
from database.models import (
    InvoiceHeader,
    Customer,
    Vendor
)


def save_ocr_invoice(data):
    """
    Save OCR extracted invoice into invoice_header table.
    """

    invoice_date = None

    try:
        if data["invoice_date"]:
            invoice_date = datetime.strptime(
                data["invoice_date"],
                "%Y-%m-%d"
            ).date()
    except:
        invoice_date = None

    invoice = InvoiceHeader(

        InvoiceNumber=data["invoice_number"],

        CustomerID=int(data["customer"]),

        VendorID=int(data["vendor"]),

        InvoiceDate=invoice_date,

        SubTotal=0,

        GSTAmount=float(data["gst"] or 0),

        GrandTotal=float(data["grand_total"] or 0),

        Status="Pending",

        PaymentStatus="Pending"

    )

    db.session.add(invoice)

    db.session.commit()

    return invoice.InvoiceID