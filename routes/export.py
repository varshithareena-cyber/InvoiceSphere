from flask import Blueprint, send_file
from sqlalchemy import text

from database.db import db
from services.export_service import create_excel

export_bp = Blueprint("export_bp", __name__)


@export_bp.route("/export/invoices")
def export_invoices():

    result = db.session.execute(text("""
        SELECT
            InvoiceNumber,
            VendorNumber,
            VendorName,
            InvoiceDate,
            InvoiceAmount,
            CompanyCode,
            Status
        FROM invoicedetails
        ORDER BY InvoiceNumber
    """))

    rows = result.fetchall()

    data = []

    for row in rows:

        data.append([
            row.InvoiceNumber,
            row.VendorNumber,
            row.VendorName,
            str(row.InvoiceDate),
            float(row.InvoiceAmount),
            row.CompanyCode,
            row.Status
        ])

    headers = [
        "Invoice Number",
        "Vendor Number",
        "Vendor Name",
        "Invoice Date",
        "Invoice Amount",
        "Company Code",
        "Status"
    ]

    output = create_excel(
        data,
        headers,
        "Invoices"
    )

    return send_file(
        output,
        as_attachment=True,
        download_name="Invoices.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


@export_bp.route("/export/history")
def export_history():

    result = db.session.execute(text("""
        SELECT
            DownloadID,
            Username,
            InvoiceNumber,
            DownloadTime
        FROM downloadhistory
        ORDER BY DownloadTime DESC
    """))

    rows = result.fetchall()

    data = []

    for row in rows:

        data.append([
            row.DownloadID,
            row.Username,
            row.InvoiceNumber,
            str(row.DownloadTime)
        ])

    headers = [
        "Download ID",
        "Username",
        "Invoice Number",
        "Download Time"
    ]

    output = create_excel(
        data,
        headers,
        "Download History"
    )

    return send_file(
        output,
        as_attachment=True,
        download_name="DownloadHistory.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )