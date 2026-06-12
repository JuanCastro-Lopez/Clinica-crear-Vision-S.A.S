from flask import Blueprint
from flask import render_template

from utils.helpers import login_required

from services.dashboard_service import (
    total_pacientes,
    total_citas,
    total_medicamentos,
    total_facturas,
    stock_bajo,
    citas_por_estado,
    facturas_por_mes
)

dashboard_bp = Blueprint(
    'dashboard',
    __name__
)


# =========================
# DASHBOARD
# =========================

@dashboard_bp.route('/dashboard')
@login_required
def dashboard():

    # =========================
    # DATOS GRÁFICA CITAS
    # =========================

    datos_citas = citas_por_estado()

    labels_citas = [
        item['estado']
        for item in datos_citas
    ]

    valores_citas = [
        item['total']
        for item in datos_citas
    ]


    # =========================
    # DATOS FACTURAS
    # =========================

    datos_facturas = facturas_por_mes()

    labels_facturas = [
        item['mes']
        for item in datos_facturas
    ]

    valores_facturas = [
        item['total']
        for item in datos_facturas
    ]


    # =========================
    # RENDER TEMPLATE
    # =========================

    return render_template(
        'dashboard/dashboard.html',

        total_pacientes=total_pacientes(),

        total_citas=total_citas(),

        total_medicamentos=total_medicamentos(),

        total_facturas=total_facturas(),

        stock_bajo=stock_bajo(),

        labels_citas=labels_citas,

        valores_citas=valores_citas,

        labels_facturas=labels_facturas,

        valores_facturas=valores_facturas
    )
