from extension import db
from models.books import Books
from models.bookauthors import BookAuthors
from models.bookcategories import BookCategories

class BookService:
    model = Books

    def get_query(self):
        return Books.query

    def update(self, bookid, data):
        book = Books.query.get_or_404(bookid)

        # 1️⃣ Update book fields
        book.booktitle = data["booktitle"]
        book.bookprice = data["bookprice"]
        book.bookquantity = data["bookquantity"]

        # 2️⃣ Remove old relations
        BookAuthors.query.filter_by(bookid=bookid).delete()
        BookCategories.query.filter_by(bookid=bookid).delete()

        # 3️⃣ Insert new authors
        for author_id in data.get("authors", []):
            db.session.add(
                BookAuthors(bookid=bookid, authorid=author_id)
            )

        # 4️⃣ Insert new categories
        for category_id in data.get("categories", []):
            db.session.add(
                BookCategories(bookid=bookid, categoryid=category_id)
            )

        db.session.commit()
        return book
    def get_all(self):
        books = Books.query.all()
        return [self.serialize(book) for book in books]

    def serialize(self, book):
        return {
            "bookid": book.bookid,
            "booktitle": book.booktitle,
            "bookprice": book.bookprice,
            "bookquantity": book.bookquantity,
            "bookimage": book.bookimage,

            "authors": [
                {
                    "id": ba.author.id,
                    "authorname": ba.author.authorname
                }
                for ba in book.authors
            ],

            "categories": [
                {
                    "categoryid": bc.category.categoryid,
                    "categoryname": bc.category.categoryname
                }
                for bc in book.categories
            ]
        }
    
    def create(self, data,image_path):
        # 1️⃣ Extract normal columns
        book = Books(
            booktitle=data.get("booktitle"),
            bookprice=data.get("bookprice"),
            bookquantity=data.get("bookquantity"),
            bookimage=image_path
        )
        db.session.add(book)
        db.session.flush()  # 🔥 get bookid without commit

        author_ids = data.getlist("authors[]")
        category_ids = data.getlist("categories[]")
        # 2️⃣ Insert authors (many-to-many)
        for author_id in  author_ids:
            db.session.add(
                BookAuthors(
                    bookid=book.bookid,
                    authorid=author_id
                )
            )

        # 3️⃣ Insert categories (many-to-many)
        for category_id in category_ids:
            db.session.add(
                BookCategories(
                    bookid=book.bookid,
                    categoryid=category_id
                )
            )

        db.session.commit()
        return book
