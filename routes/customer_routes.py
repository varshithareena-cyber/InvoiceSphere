from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from services.customer_service import (
    get_all_customers,
    add_customer,
    delete_customer,
    search_customers
)

customer_bp = Blueprint("customer_bp", __name__)


@customer_bp.route("/customers", methods=["GET", "POST"])
def customers():

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    if request.method == "POST":

        data = {
            "CustomerName": request.form["CustomerName"],
            "CompanyName": request.form["CompanyName"],
            "Email": request.form["Email"],
            "Phone": request.form["Phone"],
            "GSTNumber": request.form["GSTNumber"],
            "Address": request.form["Address"],
            "City": request.form["City"],
            "State": request.form["State"],
            "Pincode": request.form["Pincode"]
        }

        add_customer(data)

        return redirect(url_for("customer_bp.customers"))

    keyword = request.args.get("search")

    if keyword:
        customers = search_customers(keyword)
    else:
        customers = get_all_customers()

    return render_template(
        "customers.html",
        customers=customers
    )


@customer_bp.route("/customer/delete/<int:customer_id>")
def delete(customer_id):

    if "user" not in session:
        return redirect(url_for("auth_bp.login"))

    delete_customer(customer_id)

    return redirect(url_for("customer_bp.customers"))