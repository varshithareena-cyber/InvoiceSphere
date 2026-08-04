import os

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def generate_invoice_pdf(invoice):

    folder = "generated_pdfs"

    os.makedirs(folder, exist_ok=True)

    filename = f"{invoice.InvoiceNumber}.pdf"

    filepath = os.path.join(folder, filename)

    c = canvas.Canvas(filepath, pagesize=A4)

    width, height = A4

    y = height - 50

    # ==========================
    # Title
    # ==========================

    c.setFont("Helvetica-Bold", 20)
    c.drawString(220, y, "INVOICE")

    y -= 50

    c.setFont("Helvetica", 12)

    # ==========================
    # Invoice Details
    # ==========================

    c.drawString(50, y, f"Invoice Number : {invoice.InvoiceNumber}")

    y -= 25

    c.drawString(50, y, f"Invoice Date : {invoice.InvoiceDate}")

    y -= 25

    c.drawString(50, y, f"Customer ID : {invoice.CustomerID}")

    y -= 25

    c.drawString(50, y, f"Vendor ID : {invoice.VendorID}")

    y -= 25

    c.drawString(50, y, f"Subtotal : ₹ {invoice.SubTotal}")

    y -= 25

    c.drawString(50, y, f"GST : ₹ {invoice.GSTAmount}")

    y -= 25

    c.drawString(50, y, f"Grand Total : ₹ {invoice.GrandTotal}")

    y -= 35

    # ==========================
    # Invoice Status
    # ==========================

    c.setFont("Helvetica-Bold", 13)

    c.drawString(50, y, "Invoice Status")

    y -= 25

    c.setFont("Helvetica", 12)

    c.drawString(50, y, f"Status : {invoice.Status}")

    y -= 25

    # ==========================
    # Payment Status
    # ==========================

    c.drawString(50, y, f"Payment Status : {invoice.PaymentStatus}")

    y -= 25

    # ==========================
    # Payment Date
    # ==========================

    if invoice.PaymentDate:

        c.drawString(
            50,
            y,
            f"Payment Date : {invoice.PaymentDate}"
        )

    else:

        c.drawString(
            50,
            y,
            "Payment Date : -"
        )

    y -= 25

    # ==========================
    # Due Date
    # ==========================

    if invoice.DueDate:

        c.drawString(
            50,
            y,
            f"Due Date : {invoice.DueDate}"
        )

    else:

        c.drawString(
            50,
            y,
            "Due Date : -"
        )

    # ==========================
    # Save PDF
    # ==========================

    c.save()

    return filepath