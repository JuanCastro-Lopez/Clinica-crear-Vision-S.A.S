from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from utils.helpers import login_required

from services.factura_service import (
    obtener_facturas,
    obtener_pacientes,
    crear_factura
)


factura_bp = Blueprint(
    'facturacion',
    __name__
)


# =========================
# LISTAR FACTURAS
# =========================

@factura_bp.route('/facturacion')
@login_required
def facturacion():

    facturas = obtener_facturas()

    return render_template(
        'facturacion/facturas.html',
        facturas=facturas
    )


# =========================
# GENERAR FACTURA
# =========================

@factura_bp.route(
    '/generar_factura',
    methods=['GET', 'POST']
)
@login_required
def generar_factura():

    pacientes = obtener_pacientes()

    if request.method == 'POST':

        crear_factura(
            request.form['paciente_id'],
            request.form['fecha'],
            request.form['total']
        )

        return redirect('/facturacion')

    return render_template(
        'facturacion/generar_factura.html',
        pacientes=pacientes
    )