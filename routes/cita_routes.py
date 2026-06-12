from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from utils.helpers import login_required

from services.cita_service import (
    obtener_citas,
    obtener_cita_por_id,
    obtener_pacientes,
    obtener_medicos,
    crear_cita as guardar_cita,
    actualizar_cita,
    cancelar_cita
)


cita_bp = Blueprint(
    'citas',
    __name__
)


# =========================
# LISTAR CITAS
# =========================

@cita_bp.route('/citas')
@login_required
def citas():

    citas = obtener_citas()

    return render_template(
        'citas/citas.html',
        citas=citas
    )


# =========================
# CREAR CITA
# =========================

@cita_bp.route(
    '/crear_cita',
    methods=['GET', 'POST']
)
@login_required
def crear_cita():

    pacientes = obtener_pacientes()

    medicos = obtener_medicos()

    error = None

    if request.method == 'POST':

        resultado = guardar_cita(
            request.form['paciente_id'],
            request.form['medico_id'],
            request.form['fecha'],
            request.form['hora']
        )

        if resultado:
            return redirect('/citas')

        error = 'El médico ya tiene una cita programada en esa fecha y hora.'

    return render_template(
        'citas/agendar_cita.html',
        pacientes=pacientes,
        medicos=medicos,
        error=error
    )


# =========================
# EDITAR CITA
# =========================

@cita_bp.route(
    '/editar_cita/<int:id>',
    methods=['GET', 'POST']
)
@login_required
def editar_cita(id):

    cita = obtener_cita_por_id(id)

    pacientes = obtener_pacientes()

    medicos = obtener_medicos()

    if request.method == 'POST':

        actualizar_cita(
            id,
            request.form['paciente_id'],
            request.form['medico_id'],
            request.form['fecha'],
            request.form['hora'],
            request.form['estado']
        )

        return redirect('/citas')

    return render_template(
        'citas/editar_cita.html',
        cita=cita,
        pacientes=pacientes,
        medicos=medicos
    )


# =========================
# CANCELAR CITA
# =========================

@cita_bp.route('/cancelar_cita/<int:id>')
@login_required
def cancelar(id):

    cancelar_cita(id)

    return redirect('/citas')