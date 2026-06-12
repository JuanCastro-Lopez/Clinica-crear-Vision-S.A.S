from flask import Blueprint
from flask import render_template
from utils.helpers import login_required
from services.reporte_service import (
    obtener_total_pacientes,
    obtener_total_citas,
    obtener_total_ingresos,
    obtener_stock_bajo
)

from services.dashboard_service import (
    total_pacientes,
    total_citas,
    total_medicamentos,
    total_facturas,
    stock_bajo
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

    return render_template(
        'dashboard/dashboard.html',

        total_pacientes=obtener_total_pacientes(),
        total_citas=obtener_total_citas(),
        total_ingresos=obtener_total_ingresos(),
        stock_bajo=obtener_stock_bajo()
    )