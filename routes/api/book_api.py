from flask import Blueprint, request, jsonify
from services.book_service import BookService
from flask import request
from werkzeug.utils import secure_filename
import os
from flask import current_app
from routes.auth_guard import admin_required

book_api = Blueprint("book_api", __name__, url_prefix="/api/books")


def _get_pagination_args():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)
    page = 1 if page < 1 else page
    per_page = 10 if per_page < 1 else min(per_page, 100)
    return page, per_page

@book_api.route("", methods=["POST"])
@admin_required
def create_book():
    data = request.form
    file = request.files.get("image")
    image_path = None
    if file:
        filename = secure_filename(file.filename)
        upload_dir = current_app.config["UPLOAD_FOLDER"]
        os.makedirs(upload_dir, exist_ok=True)

        file.save(os.path.join(upload_dir, filename))
        image_path = f"uploads/books/{filename}"
    
    service = BookService()
    #book = service.create(request.json)
    book = service.create(data, image_path)
    return jsonify(book.to_dict())

@book_api.route("", methods=["GET"])
@admin_required
def get_books():
    page, per_page = _get_pagination_args()
    service = BookService()
    books_query = service.get_query().order_by(service.model.bookid.desc())
    pagination = books_query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify(
        {
            "items": [service.serialize(book) for book in pagination.items],
            "pagination": {
                "page": page,
                "per_page": per_page,
                "total": pagination.total,
                "pages": pagination.pages,
                "has_prev": pagination.has_prev,
                "has_next": pagination.has_next,
            },
        }
    )

@book_api.route("/<int:bookid>", methods=["PUT"])
@admin_required
def update_book(bookid):
    service = BookService()
    book = service.update(bookid, request.json)
    return jsonify({"message": "Book updated successfully"})

