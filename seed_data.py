from datetime import UTC, datetime

from app import create_app
from extension import db
from models.authors import Authors
from models.bookauthors import BookAuthors
from models.bookcategories import BookCategories
from models.books import Books
from models.categories import Categories
from models.orderitems import OrderItems
from models.orders import Orders
from models.payments import Payment
from models.user import User


def reset_and_seed():
    app = create_app()

    with app.app_context():
        db.drop_all()
        db.create_all()

        users_data = [
            ("Admin User", "admin@gmail.com", "9999000000", "Pune, Maharashtra", "admin", "admin@123"),
            ("Aarav Sharma", "aarav.sharma@gmail.com", "9876500001", "Mumbai, Maharashtra", "user", "user@123"),
            ("Diya Mehta", "diya.mehta@gmail.com", "9876500002", "Ahmedabad, Gujarat", "user", "user@123"),
            ("Rohan Kulkarni", "rohan.kulkarni@gmail.com", "9876500003", "Nashik, Maharashtra", "user", "user@123"),
            ("Sneha Patil", "sneha.patil@gmail.com", "9876500004", "Kolhapur, Maharashtra", "user", "user@123"),
            ("Vikram Joshi", "vikram.joshi@gmail.com", "9876500005", "Nagpur, Maharashtra", "user", "user@123"),
            ("Neha Reddy", "neha.reddy@gmail.com", "9876500006", "Hyderabad, Telangana", "user", "user@123"),
            ("Aditya Verma", "aditya.verma@gmail.com", "9876500007", "Indore, Madhya Pradesh", "user", "user@123"),
            ("Pooja Nair", "pooja.nair@gmail.com", "9876500008", "Kochi, Kerala", "user", "user@123"),
            ("Karan Singh", "karan.singh@gmail.com", "9876500009", "Jaipur, Rajasthan", "user", "user@123"),
            ("Isha Gupta", "isha.gupta@gmail.com", "9876500010", "Lucknow, Uttar Pradesh", "user", "user@123"),
            ("Rahul Bansal", "rahul.bansal@gmail.com", "9876500011", "Delhi", "user", "user@123"),
            ("Ananya Rao", "ananya.rao@gmail.com", "9876500012", "Bengaluru, Karnataka", "user", "user@123"),
            ("Yash Desai", "yash.desai@gmail.com", "9876500013", "Surat, Gujarat", "user", "user@123"),
            ("Meera Iyer", "meera.iyer@gmail.com", "9876500014", "Chennai, Tamil Nadu", "user", "user@123"),
            ("Siddharth Jain", "siddharth.jain@gmail.com", "9876500015", "Bhopal, Madhya Pradesh", "user", "user@123"),
            ("Tanvi Chavan", "tanvi.chavan@gmail.com", "9876500016", "Pune, Maharashtra", "user", "user@123"),
            ("Harsh Vora", "harsh.vora@gmail.com", "9876500017", "Rajkot, Gujarat", "user", "user@123"),
            ("Priya Das", "priya.das@gmail.com", "9876500018", "Kolkata, West Bengal", "user", "user@123"),
            ("Manav Arora", "manav.arora@gmail.com", "9876500019", "Chandigarh", "user", "user@123"),
        ]

        for idx, (name, email, mobile, address, role, pwd) in enumerate(users_data, start=1):
            user = User(
                id=idx,
                name=name,
                email=email,
                mobile=mobile,
                address=address,
                role=role,
                is_active=True,
                created_at=datetime.now(UTC),
            )
            user.set_password(pwd)
            db.session.add(user)

        author_names = [
            "Chetan Bhagat",
            "Amish Tripathi",
            "Sudha Murty",
            "Ruskin Bond",
            "R. K. Narayan",
            "Arundhati Roy",
            "Jhumpa Lahiri",
            "Paulo Coelho",
            "George Orwell",
            "J. K. Rowling",
        ]
        authors = []
        for author_name in author_names:
            author = Authors(authorname=author_name)
            authors.append(author)
            db.session.add(author)

        category_names = [
            "Fiction",
            "Non-Fiction",
            "Biography",
            "Science",
            "Technology",
            "Business",
            "Self-Help",
            "History",
        ]
        categories = []
        for category_name in category_names:
            category = Categories(categoryname=category_name)
            categories.append(category)
            db.session.add(category)

        db.session.flush()

        book_titles = [
            "The Silent River",
            "Startup Blueprint",
            "Python in Practice",
            "Mindset Mastery",
            "Legacy of Kings",
            "Midnight in Mumbai",
            "Data Structures Simplified",
            "Financial Freedom 101",
            "Wings of Courage",
            "Shadows of Time",
            "AI for Beginners",
            "The Last Letter",
            "Power of Habits",
            "Journey to Himalayas",
            "Modern Web Design",
            "The Innovation Code",
            "Echoes of History",
            "Smart Investing",
            "Beyond the Classroom",
            "Daily Stoic Life",
        ]

        books = []
        for idx, title in enumerate(book_titles, start=1):
            book = Books(
                booktitle=title,
                bookprice=200 + (idx * 35),
                bookquantity=25 + (idx % 7) * 5,
                bookimage=None,
            )
            books.append(book)
            db.session.add(book)

        db.session.flush()

        for idx, book in enumerate(books):
            author_1 = authors[idx % len(authors)]
            category_1 = categories[idx % len(categories)]
            db.session.add(BookAuthors(bookid=book.bookid, authorid=author_1.id))
            db.session.add(BookCategories(bookid=book.bookid, categoryid=category_1.categoryid))

            if idx % 3 == 0:
                author_2 = authors[(idx + 3) % len(authors)]
                category_2 = categories[(idx + 2) % len(categories)]
                db.session.add(BookAuthors(bookid=book.bookid, authorid=author_2.id))
                db.session.add(BookCategories(bookid=book.bookid, categoryid=category_2.categoryid))

        db.session.flush()

        order_count = 0
        payment_count = 0
        for user_id in range(2, 11):
            for offset in range(2):
                order_count += 1
                book_1 = books[(user_id + offset) % len(books)]
                book_2 = books[(user_id + offset + 5) % len(books)]
                qty_1 = 1 + ((user_id + offset) % 2)
                qty_2 = 1

                if book_1.bookquantity < qty_1 or book_2.bookquantity < qty_2:
                    continue

                order = Orders(userid=user_id, status="PLACED", total_amount=0)
                db.session.add(order)
                db.session.flush()

                db.session.add(
                    OrderItems(orderid=order.id, bookid=book_1.bookid, quantity=qty_1, price=book_1.bookprice)
                )
                db.session.add(
                    OrderItems(orderid=order.id, bookid=book_2.bookid, quantity=qty_2, price=book_2.bookprice)
                )

                book_1.bookquantity -= qty_1
                book_2.bookquantity -= qty_2
                total_amount = (qty_1 * book_1.bookprice) + (qty_2 * book_2.bookprice)
                order.total_amount = total_amount

                if order_count % 2 == 0:
                    order.status = "PAID"
                    payment_count += 1
                    db.session.add(
                        Payment(
                            order_id=order.id,
                            amount=total_amount,
                            payment_method="UPI" if payment_count % 2 else "Card",
                            payment_status="SUCCESS",
                            transaction_id=f"TXN-SEED-{payment_count:04d}",
                        )
                    )

        db.session.commit()

        print("Database reset and seed complete.")
        print("Admin Login -> email: admin@gmail.com | password: admin@123")
        print("Sample User Login -> email: aarav.sharma@gmail.com | password: user@123")
        print("Total users:", User.query.count())
        print("Total books:", Books.query.count())
        print("Total orders:", Orders.query.count())
        print("Total payments:", Payment.query.count())


if __name__ == "__main__":
    reset_and_seed()
