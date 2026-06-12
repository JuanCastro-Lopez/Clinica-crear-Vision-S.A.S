from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import flash

from utils.helpers import login_required

from services.paciente_service import (
    obtener_pacientes,
    obtener_paciente_por_id,
    crear_paciente as guardar_paciente,
    actualizar_paciente,
    eliminar_paciente,
    obtener_paciente_completo,
    crear_historia_clinica,
    validar_cedula
)

paciente_bp = Blueprint(
    'pacientes',
    __name__
)


# =========================
# LISTAR PACIENTES
# =========================

@paciente_bp.route('/pacientes')
@login_required
def pacientes():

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

    eps = request.args.get(
        'eps',
        ''
    )


    resultado = obtener_pacientes(

        pagina=pagina,

        por_pagina=10,

        busqueda=busqueda,

        estado=estado,

        eps=eps

    )


    return render_template(

        'pacientes/pacientes.html',

        pacientes=resultado['pacientes'],

        total=resultado['total'],

        paginas=resultado['paginas'],

        pagina_actual=pagina,

        busqueda=busqueda,

        estado=estado,

        eps_actual=eps

    )


# =========================
# CREAR PACIENTE
# =========================

@paciente_bp.route(
    '/crear_paciente',
    methods=['GET', 'POST']
)
@login_required
def crear_paciente():

    if request.method == 'POST':


        # =========================
        # VALIDAR NOMBRE
        # =========================

        if not request.form['nombre']:

            flash(
                'El nombre es obligatorio.',
                'danger'
            )

            return redirect('/crear_paciente')


        # =========================
        # VALIDAR CÉDULA
        # =========================

        cedula_existente = validar_cedula(
            request.form['cedula']
        )

        if cedula_existente:

            flash(
                'La cédula ya se encuentra registrada.',
                'danger'
            )

            return redirect('/crear_paciente')


        # =========================
        # GUARDAR PACIENTE
        # =========================

        guardar_paciente(

            request.form['nombre'],
            request.form['apellido'],
            request.form['tipo_documento'],
            request.form['cedula'],
            request.form['fecha_nacimiento'],
            request.form['genero'],
            request.form['tipo_sangre'],
            request.form['telefono'],
            request.form['correo'],
            request.form['direccion'],
            request.form['ciudad'],
            request.form['departamento'],
            request.form['eps'],
            request.form['tipo_afiliacion'],
            request.form['contacto_emergencia'],
            request.form['telefono_emergencia'],
            request.form['alergias'],
            request.form['antecedentes']

        )

        flash(
            'Paciente registrado correctamente.',
            'success'
        )

        return redirect('/pacientes')


    return render_template(
        'pacientes/crear_paciente.html'
    )


# =========================
# EDITAR PACIENTE
# =========================

@paciente_bp.route(
    '/editar_paciente/<int:id>',
    methods=['GET', 'POST']
)
@login_required
def editar_paciente(id):

    paciente = obtener_paciente_por_id(id)

    if request.method == 'POST':

        actualizar_paciente(

            id,

            request.form['nombre'],
            request.form['apellido'],
            request.form['tipo_documento'],
            request.form['cedula'],
            request.form['fecha_nacimiento'],
            request.form['genero'],
            request.form['tipo_sangre'],
            request.form['telefono'],
            request.form['correo'],
            request.form['direccion'],
            request.form['ciudad'],
            request.form['departamento'],
            request.form['eps'],
            request.form['tipo_afiliacion'],
            request.form['contacto_emergencia'],
            request.form['telefono_emergencia'],
            request.form['alergias'],
            request.form['antecedentes'],
            request.form['estado']

        )

        flash(
            'Paciente actualizado correctamente.',
            'warning'
        )

        return redirect('/pacientes')


    return render_template(
        'pacientes/editar_paciente.html',
        paciente=paciente
    )


# =========================
# PERFIL PACIENTE
# =========================

@paciente_bp.route('/paciente/<int:id>')
@login_required
def perfil_paciente(id):

    datos = obtener_paciente_completo(id)

    return render_template(

        'pacientes/perfil_paciente.html',

        paciente=datos['paciente'],
        citas=datos['citas'],
        facturas=datos['facturas'],
        historias=datos['historias']

    )


# =========================
# CREAR HISTORIA CLÍNICA
# =========================

@paciente_bp.route(
    '/crear_historia/<int:paciente_id>',
    methods=['POST']
)
@login_required
def guardar_historia(paciente_id):

    diagnostico = request.form['diagnostico']

    tratamiento = request.form['tratamiento']

    observaciones = request.form['observaciones']

    fecha = request.form['fecha']

    crear_historia_clinica(

        paciente_id,
        diagnostico,
        tratamiento,
        observaciones,
        fecha

    )

    flash(
        'Historia clínica registrada.',
        'success'
    )

    return redirect(
        f'/paciente/{paciente_id}'
    )


# =========================
# ELIMINAR PACIENTE
# =========================

@paciente_bp.route('/eliminar_paciente/<int:id>')
@login_required
def borrar_paciente(id):

    eliminar_paciente(id)

    flash(
        'Paciente eliminado correctamente.',
        'danger'
    )

    return redirect('/pacientes')