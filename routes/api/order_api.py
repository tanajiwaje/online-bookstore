from flask import Blueprint, request, jsonify
from services.order_service import OrderService
from routes.auth_guard import admin_required
from models.orders import Orders

order_api = Blueprint("order_api", __name__, url_prefix="/api/orders")

service = OrderService()


def _get_pagination_args():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)
    page = 1 if page < 1 else page
    per_page = 10 if per_page < 1 else min(per_page, 100)
    return page, per_page

@order_api.route("", methods=["POST"])
@admin_required
def create_order():
    try:
        data = request.get_json()
        order = service.create(data)
        return jsonify(service.serialize(order)), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 400

@order_api.route("", methods=["GET"])
@admin_required
def get_orders():
    page, per_page = _get_pagination_args()
    pagination = Orders.query.order_by(Orders.id.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    return jsonify(
        {
            "items": [service.serialize(order) for order in pagination.items],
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

@order_api.route("/<int:orderid>", methods=["GET"])
@admin_required
def get_order(orderid):
    order = service.get_by_id(orderid)
    if not order:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(service.serialize(order))
