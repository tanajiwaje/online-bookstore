from flask import Blueprint, request, jsonify
from services.payment_service import PaymentService
from models.orders import Orders
from models.payments import Payment
from routes.auth_guard import admin_required

payment_api = Blueprint(
    "payment_api",
    __name__,
    url_prefix="/api/payment"
)

service = PaymentService()


def _get_pagination_args():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)
    page = 1 if page < 1 else page
    per_page = 10 if per_page < 1 else min(per_page, 100)
    return page, per_page

# CREATE PAYMENT
@payment_api.route("", methods=["POST"])
@admin_required
def create_payment():
    try:
        data = request.get_json()
        payment = service.create_payment(data)
        return jsonify(payment), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# GET ALL PAYMENTS
@payment_api.route("", methods=["GET"])
@admin_required
def get_payments():
    page, per_page = _get_pagination_args()
    pagination = Payment.query.order_by(Payment.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    return jsonify(
        {
            "items": [service.serialize(payment) for payment in pagination.items],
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


# GET PAYMENT BY ID
@payment_api.route("/<int:paymentid>", methods=["GET"])
@admin_required
def get_payment(paymentid):
    payment = service.get_by_id(paymentid)
    if not payment:
        return jsonify({"error": "payment not found"}), 404
    return jsonify(payment)


# GET UNPAID ORDERS (FOR PAYMENT DROPDOWN)
@payment_api.route("/unpaid-orders", methods=["GET"])
@admin_required
def unpaid_orders():
    orders = Orders.query.filter(~Orders.payment.has()).all()

    return jsonify([
        {
            "id": o.id,
            "orderid": o.id,
            "total_amount": o.total_amount
        } for o in orders
    ])

