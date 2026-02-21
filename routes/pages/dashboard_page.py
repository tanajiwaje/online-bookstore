from flask import Blueprint, render_template
from routes.auth_guard import admin_required

dashboard_page = Blueprint("dashboard_page", __name__)

@dashboard_page.route("/protect-test")
@admin_required
def protected_test():
    return "Login working"

@dashboard_page.route("/")
@admin_required
def dashboard():
    return render_template("pages/dashboard.html")
