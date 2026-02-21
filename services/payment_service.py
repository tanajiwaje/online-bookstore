from extension import db
from models.payments import Payment
from models.orders import Orders


class PaymentService:

    def create_payment(self, data):
        """
        data = {
            "order_id": 1,
            "payment_method": "UPI",
            "transaction_id": "TXN12345"
        }
        """

        order_id = data.get("order_id")
        payment_method = data.get("payment_method")
        transaction_id = data.get("transaction_id")

        if not order_id:
            raise ValueError("Order ID is required")

        order = Orders.query.get(order_id)
        if not order:
            raise ValueError("Order not found")

        # 🔐 One Order → One Payment (business check)
        if order.payment:
            raise ValueError("Payment already exists for this order")

        payment = Payment(
            order_id=order.id,
            amount=order.total_amount,
            payment_method=payment_method,
            payment_status="SUCCESS",
            transaction_id=transaction_id
        )

        # 🔄 update order status
        order.status = "PAID"

        db.session.add(payment)
        db.session.commit()

        return self.serialize(payment)

    def get_by_order(self, order_id):
        payment = Payment.query.filter_by(order_id=order_id).first()
        if not payment:
            return None
        return self.serialize(payment)

    def serialize(self, payment):
        return {
            "payment_id": payment.id,
            "order_id": payment.order_id,
            "amount": payment.amount,
            "payment_method": payment.payment_method,
            "payment_status": payment.payment_status,
            "transaction_id": payment.transaction_id,
            "created_at": payment.created_at
        }

# ✅ ADD THIS
    def get_all(self):
        payments = Payment.query.order_by(Payment.created_at.desc()).all()
        return [self.serialize(p) for p in payments]

    # ✅ ADD THIS
    def get_by_id(self, paymentid):
        payment = Payment.query.get(paymentid)
        if not payment:
            return None
        return self.serialize(payment)

    def get_all_by_user(self, user_id):
        payments = (
            Payment.query.join(Orders, Payment.order_id == Orders.id)
            .filter(Orders.userid == user_id)
            .order_by(Payment.created_at.desc())
            .all()
        )
        return [self.serialize(p) for p in payments]

    def get_by_id_for_user(self, paymentid, user_id):
        payment = (
            Payment.query.join(Orders, Payment.order_id == Orders.id)
            .filter(Payment.id == paymentid, Orders.userid == user_id)
            .first()
        )
        if not payment:
            return None
        return self.serialize(payment)

    def unpaid_orders_for_user(self, user_id):
        orders = (
            Orders.query.filter(Orders.userid == user_id)
            .filter(~Orders.payment.has())
            .order_by(Orders.id.desc())
            .all()
        )
        return [
            {
                "id": o.id,
                "orderid": o.id,
                "total_amount": o.total_amount,
            }
            for o in orders
        ]

    def create_payment_for_user(self, user_id, data):
        order_id = data.get("order_id")
        payment_method = data.get("payment_method")
        transaction_id = data.get("transaction_id")

        if not order_id:
            raise ValueError("Order ID is required")

        order = Orders.query.filter_by(id=order_id, userid=user_id).first()
        if not order:
            raise ValueError("Order not found for this user")

        if order.payment:
            raise ValueError("Payment already exists for this order")

        payment = Payment(
            order_id=order.id,
            amount=order.total_amount,
            payment_method=payment_method,
            payment_status="SUCCESS",
            transaction_id=transaction_id,
        )
        order.status = "PAID"

        db.session.add(payment)
        db.session.commit()

        return self.serialize(payment)
