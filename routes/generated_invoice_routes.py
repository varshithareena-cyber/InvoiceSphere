from flask import (
    Blueprint,
    render_template,
    session,
    redirect,
    url_for
)

from services.generated_invoice_service import (
    get_generated_invoices
)

generated_invoice_bp = Blueprint(
    "generated_invoice_bp",
    __name__
)


@generated_invoice_bp.route("/generated_invoices")
def generated_invoices():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    invoices = get_generated_invoices()

    return render_template(
        "generated_invoices.html",
        invoices=invoices
    )