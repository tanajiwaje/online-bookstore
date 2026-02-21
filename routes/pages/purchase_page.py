from flask import Blueprint, render_template
from routes.auth_guard import admin_required

purchase_page = Blueprint("purchase_page", __name__)

@purchase_page.route("/purchase")
@admin_required
def purchase():
    return render_template("pages/purchase.html")
