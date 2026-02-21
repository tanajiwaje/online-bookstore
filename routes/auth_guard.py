from functools import wraps

from flask import abort
from flask_login import current_user, login_required


def admin_required(view_func):
    @wraps(view_func)
    @login_required
    def wrapper(*args, **kwargs):
        if current_user.role == "admin" or current_user.id == 1:
            return view_func(*args, **kwargs)
        return abort(403)

    return wrapper


def user_required(view_func):
    @wraps(view_func)
    @login_required
    def wrapper(*args, **kwargs):
        if current_user.role == "user":
            return view_func(*args, **kwargs)
        return abort(403)

    return wrapper
