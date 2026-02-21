from flask import Blueprint, jsonify, request
from flask_login import current_user

from models.books import Books
from models.orders import Orders
from models.payments import Payment
from routes.auth_guard import user_required
from services.order_service import OrderService
from services.payment_service import PaymentService

user_portal_api = Blueprint("user_portal_api", __name__, url_prefix="/api/user")

order_service = OrderService()
payment_service = PaymentService()


def _get_pagination_args():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)
    page = 1 if page < 1 else page
    per_page = 10 if per_page < 1 else min(per_page, 100)
    return page, per_page


@user_portal_api.route("/books", methods=["GET"])
@user_required
def user_books():
    page, per_page = _get_pagination_args()
    pagination = Books.query.order_by(Books.bookid.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    return jsonify(
        {
            "items": [
                {
                    "bookid": b.bookid,
                    "booktitle": b.booktitle,
                    "bookprice": b.bookprice,
                    "bookquantity": b.bookquantity,
                    "bookimage": b.bookimage,
                    "authors": [
                        {"id": ba.author.id, "authorname": ba.author.authorname}
                        for ba in b.authors
                    ],
                    "categories": [
                        {
                            "categoryid": bc.category.categoryid,
                            "categoryname": bc.category.categoryname,
                        }
                        for bc in b.categories
                    ],
                }
                for b in pagination.items
            ],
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


@user_portal_api.route("/orders", methods=["POST"])
@user_required
def create_user_order():
    try:
        data = request.get_json() or {}
        data["user_id"] = current_user.id
        order = order_service.create(data)
        return jsonify(order_service.serialize(order)), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@user_portal_api.route("/orders", methods=["GET"])
@user_required
def get_user_orders():
    page, per_page = _get_pagination_args()
    pagination = (
        Orders.query.filter_by(userid=current_user.id)
        .order_by(Orders.id.desc())
        .paginate(page=page, per_page=per_page, error_out=False)
    )
    return jsonify(
        {
            "items": [order_service.serialize(order) for order in pagination.items],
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


@user_portal_api.route("/orders/<int:orderid>", methods=["GET"])
@user_required
def get_user_order(orderid):
    order = order_service.get_by_id_for_user(orderid, current_user.id)
    if not order:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(order_service.serialize(order))


@user_portal_api.route("/payments", methods=["POST"])
@user_required
def create_user_payment():
    try:
        data = request.get_json() or {}
        payment = payment_service.create_payment_for_user(current_user.id, data)
        return jsonify(payment), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@user_portal_api.route("/payments", methods=["GET"])
@user_required
def get_user_payments():
    page, per_page = _get_pagination_args()
    pagination = (
        Payment.query.join(Orders, Payment.order_id == Orders.id)
        .filter(Orders.userid == current_user.id)
        .order_by(Payment.created_at.desc())
        .paginate(page=page, per_page=per_page, error_out=False)
    )
    return jsonify(
        {
            "items": [payment_service.serialize(payment) for payment in pagination.items],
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


@user_portal_api.route("/payments/<int:paymentid>", methods=["GET"])
@user_required
def get_user_payment(paymentid):
    payment = payment_service.get_by_id_for_user(paymentid, current_user.id)
    if not payment:
        return jsonify({"error": "Payment not found"}), 404
    return jsonify(payment)


@user_portal_api.route("/payments/unpaid-orders", methods=["GET"])
@user_required
def get_user_unpaid_orders():
    return jsonify(payment_service.unpaid_orders_for_user(current_user.id))
