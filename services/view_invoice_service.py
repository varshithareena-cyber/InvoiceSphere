from datetime import date

from database.models import (
    InvoiceHeader,
    Customer,
    Vendor
)

from database.db import db


# ==========================
# Get Invoice
# ==========================

def get_invoice(invoice_id):

    invoice = db.session.query(

        InvoiceHeader,

        Customer.CustomerName,

        Vendor.VendorName

    ).join(

        Customer,
        InvoiceHeader.CustomerID == Customer.CustomerID

    ).join(

        Vendor,
        InvoiceHeader.VendorID == Vendor.VendorID

    ).filter(

        InvoiceHeader.InvoiceID == invoice_id

    ).first()

    return invoice


# ==========================
# Mark Invoice as Paid
# ==========================

def mark_invoice_paid(invoice_id):

    invoice = InvoiceHeader.query.filter_by(
        InvoiceID=invoice_id
    ).first()

    if invoice:

        print("========== BEFORE ==========")
        print("Status :", invoice.Status)
        print("Payment :", invoice.PaymentStatus)

        invoice.Status = "Approved"
        invoice.PaymentStatus = "Paid"
        invoice.PaymentDate = date.today()

        db.session.add(invoice)
        db.session.commit()

        print("========== AFTER ==========")
        print("Status :", invoice.Status)
        print("Payment :", invoice.PaymentStatus)

        return True

    return False
# ==========================
# Approve Invoice
# ==========================

def approve_invoice(invoice_id):

    invoice = InvoiceHeader.query.filter_by(
        InvoiceID=invoice_id
    ).first()

    if invoice:

        invoice.Status = "Approved"

        db.session.commit()

        return True

    return False


# ==========================
# Reject Invoice
# ==========================

def reject_invoice(invoice_id):

    invoice = InvoiceHeader.query.filter_by(
        InvoiceID=invoice_id
    ).first()

    if invoice:

        invoice.Status = "Rejected"

        db.session.commit()

        return True

    return False
