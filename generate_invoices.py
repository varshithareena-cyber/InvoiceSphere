import os
import random
from datetime import date, timedelta

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# ==============================
# Create Folder
# ==============================

output_folder = "static/invoices"

os.makedirs(output_folder, exist_ok=True)

vendors = [
    "Dell Technologies",
    "HP India",
    "Infosys Ltd",
    "Wipro Ltd",
    "TCS",
    "IBM India",
    "Oracle India",
    "Accenture",
    "Capgemini",
    "Tech Mahindra",
    "HCL Technologies",
    "Cognizant",
    "Amazon India",
    "Google India",
    "Microsoft India",
    "Adobe India",
    "Lenovo",
    "Acer",
    "Asus",
    "Canon India"
]

company_codes = [
    "CMP01",
    "CMP02",
    "CMP03",
    "CMP04",
    "CMP05"
]

statuses = [
    "Approved",
    "Pending",
    "Rejected"
]

start_date = date(2026, 1, 1)

for i in range(200):

    invoice_number = f"INV{1001+i}"

    vendor = random.choice(vendors)

    company = random.choice(company_codes)

    status = random.choice(statuses)

    invoice_date = start_date + timedelta(days=i)

    amount = round(random.uniform(500, 50000), 2)

    pdf_path = os.path.join(
        output_folder,
        invoice_number + ".pdf"
    )

    c = canvas.Canvas(
        pdf_path,
        pagesize=A4
    )

    width, height = A4

    # ==========================
    # Title
    # ==========================

    c.setFillColor(colors.darkblue)

    c.setFont("Helvetica-Bold", 22)

    c.drawString(
        160,
        800,
        "ENTERPRISE INVOICE"
    )

    c.setStrokeColor(colors.darkblue)

    c.line(
        40,
        785,
        560,
        785
    )

    # ==========================
    # Company
    # ==========================

    c.setFillColor(colors.black)

    c.setFont("Helvetica-Bold", 16)

    c.drawString(
        40,
        750,
        "Enterprise Invoice Management Pvt. Ltd."
    )

    c.setFont("Helvetica", 11)

    c.drawString(
        40,
        730,
        "Bengaluru, Karnataka"
    )

    c.drawString(
        40,
        715,
        "Phone : +91-9876543210"
    )

    c.drawString(
        40,
        700,
        "Email : accounts@enterpriseinvoice.com"
    )

    # ==========================
    # Invoice Details
    # ==========================

    y = 650

    c.setFont("Helvetica-Bold", 13)

    c.drawString(
        40,
        y,
        "Invoice Details"
    )

    y -= 30

    c.setFont("Helvetica", 12)

    details = [

        ("Invoice Number", invoice_number),

        ("Vendor", vendor),

        ("Invoice Date", str(invoice_date)),

        ("Company Code", company),

        ("Invoice Amount", f"$ {amount:,.2f}"),

        ("Status", status)

    ]

    for label, value in details:

        c.drawString(
            60,
            y,
            f"{label}"
        )

        c.drawString(
            220,
            y,
            ":"
        )

        c.drawString(
            240,
            y,
            value
        )

        y -= 25

    # ==========================
    # Footer
    # ==========================

    c.setStrokeColor(colors.grey)

    c.line(
        40,
        120,
        560,
        120
    )

    c.setFont("Helvetica-Oblique", 10)

    c.drawString(
        40,
        100,
        "This is a system generated invoice."
    )

    c.drawString(
        40,
        85,
        "Enterprise Invoice Management and Document Retrieval System"
    )

    c.drawString(
        40,
        70,
        "MCA Final Year Project"
    )

    c.save()

print("\n====================================")
print("200 PDF Invoices Generated Successfully")
print("Location :", output_folder)
print("====================================")