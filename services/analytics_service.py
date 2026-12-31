from database.db import db
from sqlalchemy import text


def get_dashboard_analytics():

    result = {}

    # -----------------------------
    # Invoice Statistics
    # -----------------------------

    result["total"] = db.session.execute(
        text("SELECT COUNT(*) FROM invoice_header")
    ).scalar()

    result["approved"] = db.session.execute(
        text(
            "SELECT COUNT(*) FROM invoice_header "
            "WHERE Status='Approved'"
        )
    ).scalar()

    result["pending"] = db.session.execute(
        text(
            "SELECT COUNT(*) FROM invoice_header "
            "WHERE Status='Pending'"
        )
    ).scalar()

    result["rejected"] = db.session.execute(
        text(
            "SELECT COUNT(*) FROM invoice_header "
            "WHERE Status='Rejected'"
        )
    ).scalar()

    # -----------------------------
    # Downloads
    # -----------------------------

    result["downloads"] = db.session.execute(
        text("SELECT COUNT(*) FROM downloadhistory")
    ).scalar()

    # -----------------------------
    # Customers
    # -----------------------------

    result["customers"] = db.session.execute(
        text("SELECT COUNT(*) FROM customers")
    ).scalar()

    # -----------------------------
    # Vendors
    # -----------------------------

    result["vendors"] = db.session.execute(
        text("SELECT COUNT(*) FROM vendors")
    ).scalar()

    # -----------------------------
    # Generated Invoices
    # -----------------------------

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
        FROM invoice_header
        GROUP BY
            MONTH(InvoiceDate),
            MONTHNAME(InvoiceDate)
        ORDER BY MONTH(InvoiceDate)

    """)).fetchall()

    result["months"] = [row[1] for row in monthly]
    result["monthly_total"] = [row[2] for row in monthly]

    # -----------------------------
    # Company Wise Distribution
    # invoice_header has no CompanyCode
    # -----------------------------

    result["company_labels"] = []
    result["company_total"] = []

    # -----------------------------
    # Top Vendors
    # -----------------------------

    top_vendors = db.session.execute(text("""

        SELECT
            vendors.VendorName,
            COUNT(*) AS total
        FROM invoice_header
        JOIN vendors
            ON invoice_header.VendorID = vendors.VendorID
        GROUP BY vendors.VendorName
        ORDER BY total DESC
        LIMIT 5

    """)).fetchall()

    result["vendor_labels"] = [
        row[0] for row in top_vendors
    ]

    result["vendor_total"] = [
        row[1] for row in top_vendors
    ]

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
