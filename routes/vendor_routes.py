from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from services.vendor_service import (
    get_all_vendors,
    add_vendor,
    delete_vendor,
    search_vendors
)

vendor_bp = Blueprint("vendor_bp", __name__)


@vendor_bp.route("/vendors", methods=["GET", "POST"])
def vendors():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    if request.method == "POST":

        data = {
            "VendorName": request.form["VendorName"],
            "CompanyName": request.form["CompanyName"],
            "Email": request.form["Email"],
            "Phone": request.form["Phone"],
            "GSTNumber": request.form["GSTNumber"],
            "Address": request.form["Address"],
            "City": request.form["City"],
            "State": request.form["State"],
            "Pincode": request.form["Pincode"]
        }

        add_vendor(data)

        return redirect(url_for("vendor_bp.vendors"))

    keyword = request.args.get("search")

    if keyword:
        vendors = search_vendors(keyword)
    else:
        vendors = get_all_vendors()

    return render_template(
        "vendors.html",
        vendors=vendors
    )


@vendor_bp.route("/vendor/delete/<int:vendor_id>")
def delete(vendor_id):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    delete_vendor(vendor_id)

    return redirect(url_for("vendor_bp.vendors"))