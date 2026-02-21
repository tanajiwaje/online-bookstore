from flask import Blueprint, render_template
from routes.auth_guard import admin_required

books_page = Blueprint("books_page", __name__)

@books_page.route("/books")
@admin_required
def books():
    return render_template("pages/books.html")
