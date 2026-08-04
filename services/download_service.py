import os
import zipfile
from datetime import datetime

from flask import current_app
from database.db import db
from sqlalchemy import text


def save_download_history(username, invoice_number):

    sql = text("""
        INSERT INTO DownloadHistory
        (Username, InvoiceNumber)
        VALUES
        (:username,:invoice_number)
    """)

    db.session.execute(sql, {
        "username": username,
        "invoice_number": invoice_number
    })

    db.session.commit()


def create_zip(invoice_numbers, username):

    invoice_folder = os.path.join(
        current_app.root_path,
        "static",
        "invoices"
    )

    download_folder = os.path.join(
        current_app.root_path,
        "downloads"
    )

    os.makedirs(download_folder, exist_ok=True)

    zip_name = (
        "Invoices_" +
        datetime.now().strftime("%Y%m%d_%H%M%S") +
        ".zip"
    )

    zip_path = os.path.join(download_folder, zip_name)

    with zipfile.ZipFile(zip_path, "w") as zipf:

        for invoice in invoice_numbers:

            pdf = os.path.join(invoice_folder, invoice + ".pdf")

            if os.path.exists(pdf):

                zipf.write(
                    pdf,
                    arcname=os.path.basename(pdf)
                )

                save_download_history(
                    username,
                    invoice
                )

    return zip_name