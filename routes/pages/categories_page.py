from flask import Blueprint, render_template
from routes.auth_guard import admin_required

categories_page = Blueprint("categories_page", __name__)

@categories_page.route("/categories")
@admin_required
def categories():
    return render_template("pages/categories.html")
