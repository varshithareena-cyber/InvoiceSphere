from flask import Blueprint, render_template, request, redirect, url_for, flash, session

from services.auth_service import authenticate_user

auth_bp = Blueprint("auth_bp", __name__)


@auth_bp.route("/", methods=["GET", "POST"])
def login():

    if "user" in session:
        return redirect(url_for("dashboard_bp.dashboard"))

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = authenticate_user(username, password)

        if user:

            session["user"] = user.FullName
            session["role"] = user.Role

            return redirect(url_for("dashboard_bp.dashboard"))

        flash("Invalid Username or Password", "danger")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("auth_bp.login"))