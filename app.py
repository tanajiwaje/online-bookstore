from flask import Flask
from config import Config
from extension import db,migrate,login_manager,oauth

from routes.api.generic_crud_api import crud_api
from routes.api.book_api import book_api
from routes.api.order_api import order_api
from routes.api.payment_api import payment_api
from routes.api.user_portal_api import user_portal_api
from routes.pages.user_page import user_page
from routes.pages.dashboard_page import dashboard_page   # ✅ import
from routes.pages.authors_page import authors_page   # ✅ import
from routes.pages.categories_page import categories_page   # ✅ import
from routes.pages.books_page import books_page   # ✅ import
from routes.pages.purchase_page import purchase_page   # ✅ import
from routes.pages.orders_page import orders_page   # ✅ import
from routes.pages.payment_page import payment_page   # ✅ import
from routes.pages.user_portal_page import user_portal_page
from models.user import User

def create_app():
    app=Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app,db)
    login_manager.init_app(app)
    oauth.init_app(app)

    oauth.register(
    name="google",
    client_id=app.config["GOOGLE_CLIENT_ID"],
    client_secret=app.config["GOOGLE_CLIENT_SECRET"],
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={"scope": "openid email profile"},
     )

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    # with app.app_context():
    #     db.create_all()

    
  
    
    app.register_blueprint(dashboard_page)
    app.register_blueprint(user_page)
    app.register_blueprint(categories_page)
    app.register_blueprint(authors_page)
    app.register_blueprint(books_page)
    app.register_blueprint(purchase_page)
    app.register_blueprint(orders_page)
    app.register_blueprint(payment_page)
    app.register_blueprint(user_portal_page)

    app.register_blueprint(crud_api)
    app.register_blueprint(book_api)
    app.register_blueprint(order_api)
    app.register_blueprint(payment_api)
    app.register_blueprint(user_portal_api)
    
    
    return app


if __name__=="__main__":
    app=create_app()
    app.run(debug=True)
