# from flask_sqlalchemy import SQLAlchemy

# db = SQLAlchemy()

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from authlib.integrations.flask_client import OAuth

db = SQLAlchemy()
migrate = Migrate()
login_manager=LoginManager()
login_manager.login_view="user_page.login"
oauth=OAuth()

from models.user import User
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

