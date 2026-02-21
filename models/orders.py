
from extension import db
class Orders(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    userid = db.Column(db.Integer, db.ForeignKey("user.id"))
    total_amount = db.Column(db.Integer)
    status = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    items = db.relationship(
        "OrderItems",
        back_populates="order",
        cascade="all, delete-orphan"
    )

    payment=db.relationship(
        "Payment",
        back_populates="order",
        uselist=False,
        cascade="all,delete-orphan"
    )
