from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import session

from services.auth_service import validar_usuario


auth_bp = Blueprint(
    'auth',
    __name__
)


# =========================
# LOGIN
# =========================

@auth_bp.route('/', methods=['GET', 'POST'])
def login():

    error = None

    if request.method == 'POST':

        correo = request.form['correo']
        password = request.form['password']

        usuario = validar_usuario(
            correo,
            password
        )

        if usuario:

            session['usuario'] = usuario['nombre']
            session['rol'] = usuario['rol']

            return redirect('/dashboard')

        error = 'Credenciales incorrectas.'

    return render_template(
        'auth/login.html',
        error=error
    )


# =========================
# LOGOUT
# =========================

@auth_bp.route('/logout')
def logout():

    session.clear()

    return redirect('/')