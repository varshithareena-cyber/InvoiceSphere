from flask import Blueprint, render_template, request, session, redirect, url_for

from services.history_service import get_download_history

history_bp = Blueprint("history_bp", __name__)


@history_bp.route("/history", methods=["GET", "POST"])
def history():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    invoice_number = ""
    username = ""

    if request.method == "POST":

        invoice_number = request.form.get("invoice_number", "").strip()
        username = request.form.get("username", "").strip()

    history_data = get_download_history(invoice_number, username)

    print(history_data)

    return render_template(
        "history.html",
        history=history_data,
        invoice_number=invoice_number,
        username=username
    )