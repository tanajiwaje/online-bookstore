from extension import db

class Books(db.Model):
    bookid = db.Column(db.Integer, primary_key=True)
    booktitle = db.Column(db.String(150))
    bookprice = db.Column(db.Integer, nullable=False)
    bookquantity = db.Column(db.Integer, nullable=False)
    bookimage = db.Column(db.String(255))

    authors = db.relationship('BookAuthors', back_populates='book', cascade="all, delete-orphan")
    categories = db.relationship('BookCategories', back_populates='book', cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "bookid": self.bookid,
            "booktitle": self.booktitle,
            "bookprice": self.bookprice,
            "bookquantity": self.bookquantity,
             "bookimage": self.bookimage
        }
