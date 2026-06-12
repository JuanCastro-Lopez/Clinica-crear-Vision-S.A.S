from flask import Blueprint
from flask import render_template

from utils.helpers import login_required

from services.reporte_service import (
    obtener_total_pacientes,
    obtener_total_citas,
    obtener_total_ingresos,
    obtener_stock_bajo
)


reportes_bp = Blueprint(
    'reportes',
    __name__
)


# =========================
# REPORTES
# =========================

@reportes_bp.route('/reportes')
@login_required
def reportes():

    return render_template(
        'reportes/reportes.html',

        total_pacientes=obtener_total_pacientes(),

        total_citas=obtener_total_citas(),

        total_ingresos=obtener_total_ingresos(),

        stock_bajo=obtener_stock_bajo()
    )