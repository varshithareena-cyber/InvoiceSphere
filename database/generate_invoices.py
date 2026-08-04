from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

styles = getSampleStyleSheet()

output_folder = "static/invoices"
os.makedirs(output_folder, exist_ok=True)

invoices = [
    ("INV1001", "Dell Technologies", "V001", "2026-01-15", "2500.00", "CMP01", "Approved"),
    ("INV1002", "HP India", "V002", "2026-02-20", "5200.50", "CMP01", "Pending"),
    ("INV1003", "Infosys Ltd", "V003", "2026-03-05", "10000.00", "CMP02", "Approved"),
    ("INV1004", "Wipro Ltd", "V004", "2026-03-18", "3500.75", "CMP02", "Rejected"),
    ("INV1005", "TCS", "V005", "2026-04-01", "8200.00", "CMP03", "Approved"),
]

for inv in invoices:

    invoice_no, vendor_name, vendor_no, date, amount, company, status = inv

    pdf_path = os.path.join(output_folder, invoice_no + ".pdf")

    doc = SimpleDocTemplate(pdf_path)

    story = []

    story.append(Paragraph("<b>INVOICE</b>", styles["Title"]))
    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph(f"<b>Invoice Number:</b> {invoice_no}", styles["Normal"]))
    story.append(Paragraph(f"<b>Vendor Number:</b> {vendor_no}", styles["Normal"]))
    story.append(Paragraph(f"<b>Vendor Name:</b> {vendor_name}", styles["Normal"]))
    story.append(Paragraph(f"<b>Invoice Date:</b> {date}", styles["Normal"]))
    story.append(Paragraph(f"<b>Invoice Amount:</b> ${amount}", styles["Normal"]))
    story.append(Paragraph(f"<b>Company Code:</b> {company}", styles["Normal"]))
    story.append(Paragraph(f"<b>Status:</b> {status}", styles["Normal"]))

    story.append(Paragraph("<br/><br/>Thank you for your business.", styles["Normal"]))

    doc.build(story)

print("All invoice PDFs generated successfully.")