from extension import db
class OrderItems(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    orderid = db.Column(
        db.Integer,
        db.ForeignKey("orders.id", ondelete="CASCADE")
    )

    bookid = db.Column(
        db.Integer,
        db.ForeignKey("books.bookid")
    )

    quantity = db.Column(db.Integer)
    price = db.Column(db.Integer)

    order = db.relationship("Orders", back_populates="items")
    book = db.relationship("Books")
