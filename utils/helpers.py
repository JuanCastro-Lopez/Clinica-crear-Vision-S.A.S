from functools import wraps

from flask import session
from flask import redirect


# =========================
# LOGIN REQUIRED
# =========================

def login_required(f):

    @wraps(f)

    def decorated_function(*args, **kwargs):

        if 'usuario' not in session:

            return redirect('/')

        return f(*args, **kwargs)

    return decorated_function