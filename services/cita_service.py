from utils.db import get_db_connection
from datetime import datetime


# =========================
# OBTENER CITAS
# =========================

def obtener_citas(

    pagina=1,
    por_pagina=10,

    busqueda='',
    estado='',
    prioridad=''

):

    conn = get_db_connection()

    offset = (pagina - 1) * por_pagina


    # =========================
    # QUERY BASE
    # =========================

    query = '''

        SELECT

            citas.id,

            pacientes.nombre AS paciente_nombre,
            pacientes.apellido AS paciente_apellido,

            medicos.nombre AS medico_nombre,
            medicos.apellido AS medico_apellido,

            citas.especialidad,

            citas.tipo_cita,
            citas.prioridad,

            citas.fecha,
            citas.hora,

            citas.estado

        FROM citas

        JOIN pacientes
        ON citas.paciente_id = pacientes.id

        JOIN medicos
        ON citas.medico_id = medicos.id

        WHERE 1=1

    '''

    params = []


    # =========================
    # BÚSQUEDA
    # =========================

    if busqueda:

        query += '''

            AND (

                pacientes.nombre LIKE ?
                OR pacientes.apellido LIKE ?
                OR medicos.nombre LIKE ?
                OR medicos.apellido LIKE ?

            )

        '''

        busqueda_like = f'%{busqueda}%'

        params.extend([

            busqueda_like,
            busqueda_like,
            busqueda_like,
            busqueda_like

        ])


    # =========================
    # ESTADO
    # =========================

    if estado:

        query += '''

            AND citas.estado = ?

        '''

        params.append(estado)


    # =========================
    # PRIORIDAD
    # =========================

    if prioridad:

        query += '''

            AND citas.prioridad = ?

        '''

        params.append(prioridad)


    # =========================
    # TOTAL
    # =========================

    total_query = f'''

        SELECT COUNT(*)

        FROM ({query})

    '''

    total = conn.execute(

        total_query,
        params

    ).fetchone()[0]


    # =========================
    # KPIs
    # =========================

    programadas = conn.execute(

        '''

        SELECT COUNT(*)

        FROM citas

        WHERE estado = 'Programada'

        '''

    ).fetchone()[0]


    completadas = conn.execute(

        '''

        SELECT COUNT(*)

        FROM citas

        WHERE estado = 'Completada'

        '''

    ).fetchone()[0]


    canceladas = conn.execute(

        '''

        SELECT COUNT(*)

        FROM citas

        WHERE estado = 'Cancelada'

        '''

    ).fetchone()[0]


    # =========================
    # PAGINACIÓN
    # =========================

    query += '''

        ORDER BY citas.fecha DESC,
                 citas.hora DESC

        LIMIT ?
        OFFSET ?

    '''

    params.extend([

        por_pagina,
        offset

    ])


    citas = conn.execute(

        query,
        params

    ).fetchall()

    conn.close()

    return {

        'citas': citas,

        'total': total,

        'paginas': (

            total + por_pagina - 1

        ) // por_pagina,

        'programadas': programadas,

        'completadas': completadas,

        'canceladas': canceladas

    }


# =========================
# OBTENER ESPECIALIDADES
# =========================

def obtener_especialidades():

    conn = get_db_connection()

    especialidades = conn.execute(

        '''

        SELECT DISTINCT especialidad

        FROM citas

        ORDER BY especialidad ASC

        '''

    ).fetchall()

    conn.close()

    return especialidades


# =========================
# OBTENER CITA POR ID
# =========================

def obtener_cita_por_id(id):

    conn = get_db_connection()

    cita = conn.execute(
        '''
        SELECT *
        FROM citas
        WHERE id = ?
        ''',
        (id,)
    ).fetchone()

    conn.close()

    return cita


# =========================
# OBTENER PACIENTES
# =========================

def obtener_pacientes():

    conn = get_db_connection()

    pacientes = conn.execute(
        '''
        SELECT *
        FROM pacientes
        ORDER BY nombre ASC
        '''
    ).fetchall()

    conn.close()

    return pacientes


# =========================
# OBTENER MÉDICOS
# =========================

def obtener_medicos():

    conn = get_db_connection()

    medicos = conn.execute('''

        SELECT

            medicos.id,

            medicos.nombre,

            medicos.apellido,

            especialidades.nombre AS especialidad

        FROM medicos

        JOIN especialidades
        ON medicos.especialidad_id = especialidades.id

        WHERE medicos.estado = 'Activo'

        ORDER BY medicos.nombre ASC

    ''').fetchall()

    conn.close()

    return medicos


# =========================
# VALIDAR DISPONIBILIDAD
# =========================

def verificar_disponibilidad(
    medico_id,
    fecha,
    hora
):

    conn = get_db_connection()

    cita = conn.execute('''

        SELECT *

        FROM citas

        WHERE medico_id = ?
        AND fecha = ?
        AND hora = ?
        AND estado != 'Cancelada'

    ''', (
        medico_id,
        fecha,
        hora
    )).fetchone()

    conn.close()

    return cita is None


# =========================
# CREAR CITA
# =========================

def crear_cita(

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

):

    disponible = verificar_disponibilidad(
        medico_id,
        fecha,
        hora
    )

    if not disponible:
        return False

    conn = get_db_connection()

    conn.execute('''

        INSERT INTO citas
        (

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

        VALUES
        (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )

    ''', (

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

        'Programada'

    ))

    conn.commit()

    conn.close()

    return True


# =========================
# ACTUALIZAR CITA
# =========================

def actualizar_cita(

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

):

    conn = get_db_connection()

    conn.execute('''

        UPDATE citas

        SET

            paciente_id = ?,
            medico_id = ?,

            especialidad = ?,

            tipo_cita = ?,
            prioridad = ?,

            consultorio = ?,

            motivo_consulta = ?,
            observaciones = ?,

            fecha = ?,
            hora = ?,

            estado = ?

        WHERE id = ?

    ''', (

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

        estado,

        id

    ))

    conn.commit()

    conn.close()


# =========================
# CANCELAR CITA
# =========================

def cancelar_cita(id):

    conn = get_db_connection()

    conn.execute('''

        UPDATE citas

        SET estado = 'Cancelada'

        WHERE id = ?

    ''', (
        id,
    ))

    conn.commit()

    conn.close()


# =========================
# VALIDAR DISPONIBILIDAD
# =========================

def validar_disponibilidad(
    medico_id,
    fecha,
    hora
):

    conn = get_db_connection()

    cita = conn.execute(
        '''

        SELECT *

        FROM citas

        WHERE medico_id = ?
        AND fecha = ?
        AND hora = ?

        ''',
        (
            medico_id,
            fecha,
            hora
        )
    ).fetchone()

    conn.close()

    return cita


# =========================
# VALIDAR DISPONIBILIDAD EDICIÓN
# =========================

def verificar_disponibilidad_edicion(
    id,
    medico_id,
    fecha,
    hora
):

    conn = get_db_connection()

    cita = conn.execute(
        '''

        SELECT *

        FROM citas

        WHERE medico_id = ?
        AND fecha = ?
        AND hora = ?
        AND id != ?
        AND estado != 'Cancelada'

        ''',
        (
            medico_id,
            fecha,
            hora,
            id
        )
    ).fetchone()

    conn.close()

    return cita is None