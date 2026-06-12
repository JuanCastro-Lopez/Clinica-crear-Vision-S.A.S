from utils.db import get_db_connection
from datetime import datetime




# =========================
# OBTENER CITAS
# =========================

def obtener_citas():

    conn = get_db_connection()

    citas = conn.execute('''
        SELECT citas.id,
               pacientes.nombre AS paciente_nombre,
               pacientes.apellido AS paciente_apellido,
               medicos.nombre AS medico_nombre,
               citas.fecha,
               citas.hora,
               citas.estado

        FROM citas

        JOIN pacientes
        ON citas.paciente_id = pacientes.id

        JOIN medicos
        ON citas.medico_id = medicos.id
    ''').fetchall()

    conn.close()

    return citas


# =========================
# OBTENER CITA POR ID
# =========================

def obtener_cita_por_id(id):

    conn = get_db_connection()

    cita = conn.execute(
        'SELECT * FROM citas WHERE id = ?',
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
        'SELECT * FROM pacientes'
    ).fetchall()

    conn.close()

    return pacientes


# =========================
# OBTENER MÉDICOS
# =========================

def obtener_medicos():

    conn = get_db_connection()

    medicos = conn.execute(
        'SELECT * FROM medicos'
    ).fetchall()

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
        SELECT * FROM citas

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
            fecha,
            hora,
            estado
        )

        VALUES (?, ?, ?, ?, ?)
    ''', (
        paciente_id,
        medico_id,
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
            fecha = ?,
            hora = ?,
            estado = ?

        WHERE id = ?
    ''', (
        paciente_id,
        medico_id,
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

