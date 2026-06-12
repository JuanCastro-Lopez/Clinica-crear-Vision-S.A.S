from flask import Blueprint
from flask import render_template
from flask import request
from flask import send_file

from utils.helpers import login_required
from utils.pdf_generator import generar_reporte_pdf

from services.reportes_service import (

    obtener_total_pacientes,
    obtener_total_citas,
    obtener_total_ingresos,
    obtener_stock_bajo,

    citas_por_estado,
    facturas_por_mes,
    facturas_por_estado,

    citas_filtradas,

    ultimos_pacientes,
    ultimas_citas,
    ultimas_facturas,

    obtener_facturas,
    obtener_citas,
    obtener_pacientes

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

    # =========================
    # FILTROS
    # =========================

    estado = request.args.get('estado')


    # =========================
    # GRAFICA CITAS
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
    # GRAFICA FACTURAS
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
    # DONUT FACTURAS
    # =========================

    datos_estado = facturas_por_estado()

    labels_estado = [
        item['estado_pago']
        for item in datos_estado
    ]

    valores_estado = [
        item['total']
        for item in datos_estado
    ]


    # =========================
    # CITAS FILTRADAS
    # =========================

    citas_filtradas_data = citas_filtradas(
        estado
    )


    # =========================
    # ACTIVIDAD RECIENTE
    # =========================

    ultimos_pacientes_data = ultimos_pacientes()

    ultimas_citas_data = ultimas_citas()

    ultimas_facturas_data = ultimas_facturas()


    # =========================
    # TABLAS DETALLADAS
    # =========================

    facturas = obtener_facturas()

    citas = obtener_citas()

    pacientes = obtener_pacientes()


    return render_template(

        'reportes/reportes.html',

        # KPIs
        total_pacientes=obtener_total_pacientes(),

        total_citas=obtener_total_citas(),

        total_ingresos=obtener_total_ingresos(),

        stock_bajo=obtener_stock_bajo(),


        # CHARTS
        labels_citas=labels_citas,
        valores_citas=valores_citas,

        labels_facturas=labels_facturas,
        valores_facturas=valores_facturas,

        labels_estado=labels_estado,
        valores_estado=valores_estado,


        # FILTROS
        citas_filtradas=citas_filtradas_data,


        # ACTIVIDAD RECIENTE
        ultimos_pacientes=ultimos_pacientes_data,

        ultimas_citas=ultimas_citas_data,

        ultimas_facturas=ultimas_facturas_data,


        # TABLAS
        facturas=facturas,

        citas=citas,

        pacientes=pacientes

    )


# =========================
# EXPORTAR PDF
# =========================

@reportes_bp.route('/reportes/pdf')
@login_required
def exportar_pdf():

    ruta = generar_reporte_pdf(

        obtener_total_pacientes(),

        obtener_total_citas(),

        obtener_total_ingresos(),

        obtener_facturas(),

        obtener_stock_bajo()

    )

    return send_file(

        ruta,

        as_attachment=True

    )