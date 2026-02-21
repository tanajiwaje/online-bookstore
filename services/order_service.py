from extension import db
from models.orders import Orders
from models.orderitems import OrderItems
from models.books import Books

class OrderService:
   
    def get_all(self):
        orders = Orders.query.all()
        return [self.serialize(order) for order in orders]

    def serialize(self, order):
        return {
            "orderid": order.id,
            "userid": order.userid,
            "status": order.status,
            "total_amount": order.total_amount,
            "created_at": order.created_at,

            "items": [
                {
                    "bookid": item.book.bookid,
                    "booktitle": item.book.booktitle,
                    "quantity": item.quantity,
                    "price": item.price,
                    "subtotal": item.price * item.quantity,
                    "bookimage":item.book.bookimage,
                }
                for item in order.items
            ]
        }
    
    def create(self, data):
        user_id = data.get("user_id")
        items = data.get("items", [])

        if not items:
            raise ValueError("Order must contain at least one item")

        order = Orders(
            userid=user_id,
            status="PLACED",
            total_amount=0
        )

        db.session.add(order)
        db.session.flush()  # 🔥 order.id available

        total_amount = 0

        for item in items:
            book = Books.query.get(item["book_id"])

            if not book:
                raise ValueError("Book not found")

            if book.bookquantity < item["quantity"]:
                raise ValueError(f"Insufficient stock for {book.booktitle}")

            # 🔻 reduce stock
            book.bookquantity -= item["quantity"]

            line_total = book.bookprice * item["quantity"]
            total_amount += line_total

            order_item = OrderItems(
                orderid=order.id,
                bookid=book.bookid,
                quantity=item["quantity"],
                price=book.bookprice  # snapshot
            )

            db.session.add(order_item)

        order.total_amount = total_amount
        db.session.commit()

        return order
    
    def get_by_id(self, orderid):
        return Orders.query.get(orderid)

    def get_all_by_user(self, user_id):
        orders = Orders.query.filter_by(userid=user_id).order_by(Orders.id.desc()).all()
        return [self.serialize(order) for order in orders]

    def get_by_id_for_user(self, orderid, user_id):
        return Orders.query.filter_by(id=orderid, userid=user_id).first()
