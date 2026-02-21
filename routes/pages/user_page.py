from flask import request,flash,Blueprint,redirect,url_for, render_template
from flask_login import logout_user,login_required,login_user
from extension import oauth,db
from models.user import User
from routes.auth_guard import admin_required

user_page = Blueprint("user_page", __name__)


def is_admin_user(user):
    return user.role == "admin" or user.id == 1


def get_post_login_endpoint(user):
    if is_admin_user(user):
        return "dashboard_page.dashboard"
    return "user_portal_page.user_dashboard"

@user_page.route("/login/google")
def login_google():
    redirect_uri=url_for("user_page.google_callback",_external=True)
    return oauth.google.authorize_redirect(redirect_uri)

@user_page.route("/auth/google/callback")
def google_callback():
    token=oauth.google.authorize_access_token()
    user_info=token.get("userinfo")
    if not user_info:
        return "Google Login failed",400
    
    google_id=user_info["sub"]
    email=user_info["email"]
    name=user_info.get("name")

    user=User.query.filter_by(email=email).first()

    if not user:
        user=User(
            name=name,
            email=email,
            google_id=google_id,
            is_active=True,
            role="user"
        )
    elif not user.role:
        user.role = "admin" if user.id == 1 else "user"
    db.session.add(user)
    db.session.commit()
    
    login_user(user)
    return redirect(url_for(get_post_login_endpoint(user)))


@user_page.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if not user or not user.check_password(password):
            flash("Invalid email or password")
            return redirect(url_for("user_page.login"))

        if not user.role:
            user.role = "admin" if user.id == 1 else "user"
            db.session.commit()

        login_user(user)
        flash("Logged in successfully")
        return redirect(url_for(get_post_login_endpoint(user)))

    return render_template("auth/login.html")

@user_page.route("/users")
@admin_required
def users():
    return render_template("pages/users.html")


@user_page.route("/register", methods=["GET", "POST"])
def register():
    
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already registered")
            return redirect(url_for("user_page.register"))

        user = User(
            name=name,
            email=email,
            is_active=True,
            role="user"
        )
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please login.")
        return redirect(url_for("user_page.login"))

    return render_template("auth/register.html")



@user_page.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out")
    return redirect(url_for("user_page.login"))
