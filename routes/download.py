from flask import (
    Blueprint,
    session,
    redirect,
    url_for,
    send_from_directory,
    request
)

import os

from services.download_service import (
    save_download_history,
    create_zip
)

download_bp = Blueprint("download_bp", __name__)


@download_bp.route("/download/<invoice_number>")
def download(invoice_number):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    save_download_history(
        session["user"],
        invoice_number
    )

    pdf_folder = os.path.join("static", "invoices")

    return send_from_directory(
        pdf_folder,
        invoice_number + ".pdf",
        as_attachment=True
    )


@download_bp.route("/download-selected", methods=["POST"])
def download_selected():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    invoice_numbers = request.json.get("invoices", [])

    if len(invoice_numbers) == 0:

        return {
            "success": False,
            "message": "No invoice selected."
        }

    zip_name = create_zip(
        invoice_numbers,
        session["user"]
    )

    return {
        "success": True,
        "download_url": "/downloads/" + zip_name
    }


@download_bp.route("/downloads/<filename>")
def download_zip(filename):

    return send_from_directory(
        "downloads",
        filename,
        as_attachment=True
    )