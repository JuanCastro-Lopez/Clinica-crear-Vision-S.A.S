from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect

from utils.helpers import login_required

from services.paciente_service import (
    obtener_paciente_por_id
)

from services.historia_service import (
    obtener_historias_por_paciente,
    crear_historia
)

historia_bp = Blueprint(
    'historias',
    __name__
)


# =========================
# HISTORIA CLÍNICA
# =========================

@historia_bp.route(
    '/historia_clinica/<int:paciente_id>',
    methods=['GET', 'POST']
)
@login_required
def historia_clinica(paciente_id):

    paciente = obtener_paciente_por_id(
        paciente_id
    )

    historias = obtener_historias_por_paciente(
        paciente_id
    )

    if request.method == 'POST':

        crear_historia(

            request.form['cita_id'],

            paciente_id,

            request.form['medico_id'],

            request.form['motivo_consulta'],
            request.form['enfermedad_actual'],

            request.form['diagnostico'],
            request.form['tratamiento'],
            request.form['observaciones'],

            request.form['peso'],
            request.form['altura'],
            request.form['temperatura'],
            request.form['presion_arterial'],
            request.form['frecuencia_cardiaca'],

            request.form['fecha']

        )

        return redirect(
            f'/historia_clinica/{paciente_id}'
        )

    return render_template(

        'pacientes/historia_clinica.html',

        paciente=paciente,
        historias=historias

    )