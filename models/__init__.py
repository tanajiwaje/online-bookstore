# from models.user import User
# from models.book import Book

# MODEL_REGISTRY = {
#     "users": User,
#     "books": Book
# }
from models.user import User
from models.books import Books
from models.authors import Authors
from models.categories import Categories
from models.bookcategories import BookCategories
from models.bookauthors import BookAuthors
from models.payments import Payment

MODEL_REGISTRY = {
    "users": User,
    "books": Books,
    "authors": Authors,
    "categories": Categories
}