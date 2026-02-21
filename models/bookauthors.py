from extension import db

class BookAuthors(db.Model):
 

    bookid = db.Column(
        db.Integer,
        db.ForeignKey('books.bookid', ondelete="CASCADE"),
        primary_key=True
    )

    authorid = db.Column(
        db.Integer,
        db.ForeignKey('authors.id', ondelete="CASCADE"),
        primary_key=True
    )

    book = db.relationship('Books', back_populates='authors')
    author = db.relationship('Authors', back_populates='books')