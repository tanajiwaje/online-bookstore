from flask import Blueprint, jsonify, request
from services.service_factory import get_service
from routes.auth_guard import admin_required

crud_api = Blueprint("crud_api", __name__, url_prefix="/api/crud")


def _get_pagination_args():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)
    page = 1 if page < 1 else page
    per_page = 10 if per_page < 1 else min(per_page, 100)
    return page, per_page


@crud_api.route("/<entity>", methods=["GET"])
@admin_required
def get_all(entity):
    service = get_service(entity)
    if not service:
        return jsonify({"error": "Invalid entity"}), 404

    page, per_page = _get_pagination_args()
    pagination = service.model.query.paginate(page=page, per_page=per_page, error_out=False)
    items = [obj.to_dict() for obj in pagination.items]
    return jsonify(
        {
            "items": items,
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


@crud_api.route("/<entity>", methods=["POST"])
@admin_required
def create(entity):
    service = get_service(entity)
    if not service:
        return jsonify({"error": "Invalid entity"}), 404

    obj = service.create(request.json)
    return jsonify(obj.to_dict())

@crud_api.route("/<entity>/<int:id>", methods=["PUT"])
@admin_required
def update(entity, id):
    service = get_service(entity)
    if not service:
        return jsonify({"error": "Invalid entity"}), 404

    obj = service.update(id, request.json)
    if not obj:
        return jsonify({"error": "Record not found"}), 404

    return jsonify(obj.to_dict())


@crud_api.route("/<entity>/<int:id>", methods=["DELETE"])
@admin_required
def delete(entity, id):
    service = get_service(entity)
    if not service:
        return jsonify({"error": "Invalid entity"}), 404

    success = service.delete(id)
    return jsonify({"success": success})
