from database.models import (
    InvoiceHeader,
    Customer,
    Vendor
)

from database.db import db


def get_generated_invoices():

    invoices = db.session.query(

        InvoiceHeader,

        Customer.CustomerName,

        Vendor.VendorName

    ).join(

        Customer,
        InvoiceHeader.CustomerID == Customer.CustomerID

    ).join(

        Vendor,
        InvoiceHeader.VendorID == Vendor.VendorID

    ).order_by(

        InvoiceHeader.InvoiceID.desc()

    ).all()

    return invoices