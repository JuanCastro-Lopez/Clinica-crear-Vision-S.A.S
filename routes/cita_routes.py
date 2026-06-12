from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import flash

from datetime import datetime

from utils.helpers import login_required

from services.cita_service import (
    obtener_citas,
    obtener_cita_por_id,
    obtener_pacientes,
    obtener_medicos,
    obtener_especialidades,
    crear_cita as guardar_cita,
    actualizar_cita,
    cancelar_cita,
    verificar_disponibilidad,
    verificar_disponibilidad_edicion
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

    pagina = request.args.get(
        'pagina',
        1,
        type=int
    )

    busqueda = request.args.get(
        'busqueda',
        ''
    )

    estado = request.args.get(
        'estado',
        ''
    )

    prioridad = request.args.get(
        'prioridad',
        ''
    )

    datos = obtener_citas(

        pagina=pagina,

        por_pagina=10,

        busqueda=busqueda,

        estado=estado,

        prioridad=prioridad

    )

    return render_template(

        'citas/citas.html',

        citas=datos['citas'],

        total=datos['total'],

        total_paginas=datos['paginas'],

        pagina=pagina,

        busqueda=busqueda,

        estado=estado,

        prioridad=prioridad,

        programadas=datos['programadas'],

        completadas=datos['completadas'],

        canceladas=datos['canceladas']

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

    especialidades = obtener_especialidades()

    error = None

    if request.method == 'POST':

        paciente_id = request.form['paciente_id']

        medico_id = request.form['medico_id']

        especialidad = request.form['especialidad']

        tipo_cita = request.form['tipo_cita']

        prioridad = request.form['prioridad']

        consultorio = request.form['consultorio']

        motivo_consulta = request.form['motivo_consulta']

        observaciones = request.form['observaciones']

        fecha = request.form['fecha']

        hora = request.form['hora']


        # =========================
        # VALIDAR FECHA PASADA
        # =========================

        fecha_actual = datetime.now().date()

        fecha_cita = datetime.strptime(
            fecha,
            '%Y-%m-%d'
        ).date()

        if fecha_cita < fecha_actual:

            flash(
                'No se permiten fechas pasadas.',
                'danger'
            )

            return redirect('/crear_cita')


        # =========================
        # VALIDAR DISPONIBILIDAD
        # =========================

        disponible = verificar_disponibilidad(
            medico_id,
            fecha,
            hora
        )

        if not disponible:

            flash(
                'El médico ya tiene una cita en ese horario.',
                'danger'
            )

            return redirect('/crear_cita')


        # =========================
        # CREAR CITA
        # =========================

        resultado = guardar_cita(

            paciente_id,
            medico_id,

            especialidad,

            tipo_cita,
            prioridad,

            consultorio,

            motivo_consulta,
            observaciones,

            fecha,
            hora

        )

        if resultado:

            flash(
                'Cita registrada correctamente.',
                'success'
            )

            return redirect('/citas')

        error = 'Error al registrar la cita.'


    return render_template(

        'citas/agendar_cita.html',

        pacientes=[
            dict(paciente)
            for paciente in pacientes
        ],

        medicos=[
            dict(medico)
            for medico in medicos
        ],

        especialidades=[
            dict(especialidad)
            for especialidad in especialidades
        ],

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

    especialidades = obtener_especialidades()

    if request.method == 'POST':

        paciente_id = request.form['paciente_id']

        medico_id = request.form['medico_id']

        especialidad = request.form['especialidad']

        tipo_cita = request.form['tipo_cita']

        prioridad = request.form['prioridad']

        consultorio = request.form['consultorio']

        motivo_consulta = request.form['motivo_consulta']

        observaciones = request.form['observaciones']

        fecha = request.form['fecha']

        hora = request.form['hora']

        estado = request.form['estado']


        # =========================
        # VALIDAR FECHA PASADA
        # =========================

        fecha_actual = datetime.now().date()

        fecha_cita = datetime.strptime(
            fecha,
            '%Y-%m-%d'
        ).date()

        if fecha_cita < fecha_actual:

            flash(
                'No se permiten fechas pasadas.',
                'danger'
            )

            return redirect(f'/editar_cita/{id}')


        # =========================
        # VALIDAR DISPONIBILIDAD
        # =========================

        disponible = verificar_disponibilidad_edicion(
            id,
            medico_id,
            fecha,
            hora
        )

        if not disponible:

            flash(
                'El médico ya tiene una cita en ese horario.',
                'danger'
            )

            return redirect(f'/editar_cita/{id}')


        # =========================
        # ACTUALIZAR CITA
        # =========================

        actualizar_cita(

            id,

            paciente_id,
            medico_id,

            especialidad,

            tipo_cita,
            prioridad,

            consultorio,

            motivo_consulta,
            observaciones,

            fecha,
            hora,

            estado

        )

        flash(
            'Cita actualizada correctamente.',
            'warning'
        )

        return redirect('/citas')


    return render_template(

        'citas/editar_cita.html',

        cita=dict(cita),

        pacientes=[
            dict(paciente)
            for paciente in pacientes
        ],

        medicos=[
            dict(medico)
            for medico in medicos
        ],

        especialidades=[
            dict(especialidad)
            for especialidad in especialidades
        ]

    )


# =========================
# CANCELAR CITA
# =========================

@cita_bp.route('/cancelar_cita/<int:id>')
@login_required
def cancelar(id):

    cancelar_cita(id)

    flash(
        'Cita cancelada correctamente.',
        'danger'
    )

    return redirect('/citas')


# =========================
# CAMBIAR ESTADO
# =========================

@cita_bp.route(
    '/estado_cita/<int:id>',
    methods=['GET', 'POST']
)
@login_required
def estado_cita(id):

    cita = obtener_cita_por_id(id)

    if request.method == 'POST':

        nuevo_estado = request.form['estado']

        actualizar_cita(

            id,

            cita['paciente_id'],
            cita['medico_id'],

            cita['especialidad'],

            cita['tipo_cita'],
            cita['prioridad'],

            cita['consultorio'],

            cita['motivo_consulta'],
            cita['observaciones'],

            cita['fecha'],
            cita['hora'],

            nuevo_estado

        )

        flash(
            'Estado actualizado correctamente.',
            'success'
        )

        return redirect('/citas')

    return render_template(

        'citas/estado_cita.html',

        cita=dict(cita)

    )