from flask import Blueprint, render_template
from routes.auth_guard import admin_required

orders_page = Blueprint("orders_page", __name__)

@orders_page.route("/orders")
@admin_required
def purchase():
    return render_template("pages/orders.html")
