from flask import Blueprint, render_template
from routes.auth_guard import admin_required

authors_page = Blueprint("authors_page", __name__)

@authors_page.route("/authors")
@admin_required
def authors():
    return render_template("pages/authors.html")
