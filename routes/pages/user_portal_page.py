from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user

from extension import db
from routes.auth_guard import user_required

user_portal_page = Blueprint("user_portal_page", __name__, url_prefix="/user")


@user_portal_page.route("/dashboard")
@user_required
def user_dashboard():
    return render_template("user/dashboard.html")


@user_portal_page.route("/purchase")
@user_required
def user_purchase():
    return render_template("user/purchase.html")


@user_portal_page.route("/orders")
@user_required
def user_orders():
    return render_template("user/orders.html")


@user_portal_page.route("/payments")
@user_required
def user_payments():
    return render_template("user/payments.html")


@user_portal_page.route("/profile", methods=["GET", "POST"])
@user_required
def user_profile():
    if request.method == "POST":
        current_user.name = request.form.get("name") or current_user.name
        current_user.mobile = request.form.get("mobile")
        current_user.address = request.form.get("address")

        password = request.form.get("password", "").strip()
        if password:
            current_user.set_password(password)

        db.session.commit()
        flash("Profile updated successfully")
        return redirect(url_for("user_portal_page.user_profile"))

    return render_template("user/profile.html")
