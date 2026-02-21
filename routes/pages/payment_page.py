from flask import Blueprint, render_template
from routes.auth_guard import admin_required

payment_page = Blueprint("payment_page", __name__)

@payment_page.route("/payments")
@admin_required
def payment():
    return render_template("pages/payments.html")
    
