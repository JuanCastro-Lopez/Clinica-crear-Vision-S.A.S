from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from utils.helpers import login_required

from services.inventario_service import (
    obtener_medicamentos,
    registrar_medicamento,
    salida_medicamento
)


inventario_bp = Blueprint(
    'inventario',
    __name__
)


# =========================
# INVENTARIO
# =========================

@inventario_bp.route('/inventario')
@login_required
def inventario():

    medicamentos = obtener_medicamentos()

    return render_template(
        'inventario/inventario.html',
        medicamentos=medicamentos
    )


# =========================
# ENTRADA MEDICAMENTO
# =========================

@inventario_bp.route(
    '/entrada_medicamento',
    methods=['GET', 'POST']
)
@login_required
def entrada_medicamento():

    if request.method == 'POST':

        registrar_medicamento(
            request.form['nombre'],
            request.form['descripcion'],
            request.form['stock'],
            request.form['fecha_vencimiento']
        )

        return redirect('/inventario')

    return render_template(
        'inventario/entrada.html'
    )


# =========================
# SALIDA MEDICAMENTO
# =========================

@inventario_bp.route(
    '/salida_medicamento/<int:id>',
    methods=['GET', 'POST']
)
@login_required
def salida(id):

    error = None

    if request.method == 'POST':

        resultado = salida_medicamento(
            id,
            request.form['cantidad'],
            request.form['fecha']
        )

        if resultado:
            return redirect('/inventario')

        error = 'Stock insuficiente.'

    return render_template(
        'inventario/salida.html',
        medicamento_id=id,
        error=error
    )