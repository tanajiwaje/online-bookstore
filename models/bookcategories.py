from extension import db

class BookCategories(db.Model):
    

    bookid = db.Column(
        db.Integer,
        db.ForeignKey('books.bookid', ondelete="CASCADE"),
        primary_key=True
    )

    categoryid = db.Column(
        db.Integer,
        db.ForeignKey('categories.categoryid', ondelete="CASCADE"),
        primary_key=True
    )

    book = db.relationship('Books', back_populates='categories')
    category = db.relationship('Categories', back_populates='books')
