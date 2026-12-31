from datetime import date, datetime, timedelta

from database.db import db
from database.models import (
    Customer,
    Vendor,
    InvoiceHeader,
    InvoiceItem
)


# ==========================
# Generate Invoice Number
# ==========================

def generate_invoice_number():

    last_invoice = InvoiceHeader.query.order_by(
        InvoiceHeader.InvoiceID.desc()
    ).first()

    year = date.today().year

    if last_invoice:

        last_number = int(
            last_invoice.InvoiceNumber[-4:]
        )

        new_number = last_number + 1

    else:

        new_number = 1

    return f"INV{year}{new_number:04d}"


# ==========================
# Get Customers
# ==========================

def get_customers():

    return Customer.query.order_by(
        Customer.CustomerName
    ).all()


# ==========================
# Get Vendors
# ==========================

def get_vendors():

    return Vendor.query.order_by(
        Vendor.VendorName
    ).all()


# ==========================
# Check Duplicate Invoice
# ==========================

def find_duplicate_invoice(data):

    duplicate = InvoiceHeader.query.filter(

        InvoiceHeader.CustomerID == int(
            data["CustomerID"]
        ),

        InvoiceHeader.VendorID == int(
            data["VendorID"]
        ),

        InvoiceHeader.GrandTotal == data["GrandTotal"]

    ).first()

    return duplicate


# ==========================
# Save Invoice Header
# ==========================

def save_invoice_header(data):

    # Check whether a similar invoice
    # already exists before saving

    duplicate = find_duplicate_invoice(data)

    if duplicate:

        return {
            "success": False,
            "duplicate": duplicate
        }

    # Convert form date string to Python date

    invoice_date = datetime.strptime(
        data["InvoiceDate"],
        "%Y-%m-%d"
    ).date()

    # Due date = Invoice Date + 30 days

    due_date = invoice_date + timedelta(days=30)

    invoice = InvoiceHeader(

        InvoiceNumber=data["InvoiceNumber"],

        CustomerID=int(data["CustomerID"]),

        VendorID=int(data["VendorID"]),

        InvoiceDate=invoice_date,

        SubTotal=data["SubTotal"],

        GSTAmount=data["GSTAmount"],

        GrandTotal=data["GrandTotal"],

        Status="Pending",

        PaymentStatus="Pending",

        DueDate=due_date,

        PaymentDate=None

    )

    db.session.add(invoice)
    db.session.commit()

    return {
        "success": True,
        "invoice_id": invoice.InvoiceID
    }


# ==========================
# Save Invoice Item
# ==========================

def save_invoice_item(invoice_id, item):

    invoice_item = InvoiceItem(

        InvoiceID=invoice_id,

        ItemName=item["ItemName"],

        Quantity=item["Quantity"],

        UnitPrice=item["UnitPrice"],

        GSTPercent=item["GSTPercent"],

        Total=item["Total"]

    )

    db.session.add(invoice_item)
    db.session.commit()
