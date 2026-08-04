from database.db import db
from sqlalchemy import text


def get_dashboard_analytics():

    result = {}

    # -----------------------------
    # Dashboard Cards
    # -----------------------------

    result["total"] = db.session.execute(
        text("SELECT COUNT(*) FROM invoicedetails")
    ).scalar()

    result["approved"] = db.session.execute(
        text("SELECT COUNT(*) FROM invoicedetails WHERE Status='Approved'")
    ).scalar()

    result["pending"] = db.session.execute(
        text("SELECT COUNT(*) FROM invoicedetails WHERE Status='Pending'")
    ).scalar()

    result["rejected"] = db.session.execute(
        text("SELECT COUNT(*) FROM invoicedetails WHERE Status='Rejected'")
    ).scalar()

    result["downloads"] = db.session.execute(
        text("SELECT COUNT(*) FROM downloadhistory")
    ).scalar()

    # -----------------------------
    # NEW ERP Dashboard Cards
    # -----------------------------

    result["customers"] = db.session.execute(
        text("SELECT COUNT(*) FROM customers")
    ).scalar()

    result["vendors"] = db.session.execute(
        text("SELECT COUNT(*) FROM vendors")
    ).scalar()

    result["generated"] = db.session.execute(
        text("SELECT COUNT(*) FROM invoice_header")
    ).scalar()

    # -----------------------------
    # Top Downloaded Invoice
    # -----------------------------

    top = db.session.execute(text("""
        SELECT
            InvoiceNumber,
            COUNT(*) AS total
        FROM downloadhistory
        GROUP BY InvoiceNumber
        ORDER BY total DESC
        LIMIT 1
    """)).fetchone()

    if top:

        result["top_invoice"] = top[0]
        result["top_count"] = top[1]

    else:

        result["top_invoice"] = "-"
        result["top_count"] = 0

    # -----------------------------
    # Monthly Invoice Trend
    # -----------------------------

    monthly = db.session.execute(text("""

        SELECT
            MONTH(InvoiceDate) AS month_no,
            MONTHNAME(InvoiceDate) AS month_name,
            COUNT(*) AS total
        FROM invoicedetails
        GROUP BY MONTH(InvoiceDate), MONTHNAME(InvoiceDate)
        ORDER BY MONTH(InvoiceDate)

    """)).fetchall()

    result["months"] = [row[1] for row in monthly]
    result["monthly_total"] = [row[2] for row in monthly]

    # -----------------------------
    # Company Wise Distribution
    # -----------------------------

    companies = db.session.execute(text("""

        SELECT
            CompanyCode,
            COUNT(*) AS total
        FROM invoicedetails
        GROUP BY CompanyCode
        ORDER BY CompanyCode

    """)).fetchall()

    result["company_labels"] = [row[0] for row in companies]
    result["company_total"] = [row[1] for row in companies]

    # -----------------------------
    # Top Vendors
    # -----------------------------

    top_vendors = db.session.execute(text("""

        SELECT
            VendorName,
            COUNT(*) AS total
        FROM invoicedetails
        GROUP BY VendorName
        ORDER BY total DESC
        LIMIT 5

    """)).fetchall()

    result["vendor_labels"] = [row[0] for row in top_vendors]
    result["vendor_total"] = [row[1] for row in top_vendors]

    # -----------------------------
    # Recent Downloads
    # -----------------------------

    recent = db.session.execute(text("""

        SELECT
            Username,
            InvoiceNumber,
            DownloadTime
        FROM downloadhistory
        ORDER BY DownloadTime DESC
        LIMIT 5

    """)).mappings().all()

    result["recent_downloads"] = recent

    return result