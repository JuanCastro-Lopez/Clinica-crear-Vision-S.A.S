from utils.db import get_db_connection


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
# OBTENER PACIENTE POR ID
# =========================

def obtener_paciente_por_id(id):

    conn = get_db_connection()

    paciente = conn.execute(
        'SELECT * FROM pacientes WHERE id = ?',
        (id,)
    ).fetchone()

    conn.close()

    return paciente


# =========================
# VALIDAR CÉDULA
# =========================

def validar_cedula(cedula):

    conn = get_db_connection()

    paciente = conn.execute(
        '''
        SELECT *
        FROM pacientes

        WHERE cedula = ?
        ''',
        (cedula,)
    ).fetchone()

    conn.close()

    return paciente




# =========================
# CREAR PACIENTE
# =========================

def crear_paciente(
    nombre,
    apellido,
    cedula,
    telefono,
    direccion,
    aseguradora
):

    conn = get_db_connection()

    conn.execute('''
        INSERT INTO pacientes
        (
            nombre,
            apellido,
            cedula,
            telefono,
            direccion,
            aseguradora
        )

        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        nombre,
        apellido,
        cedula,
        telefono,
        direccion,
        aseguradora
    ))

    conn.commit()
    conn.close()


# =========================
# ACTUALIZAR PACIENTE
# =========================

def actualizar_paciente(
    id,
    nombre,
    apellido,
    cedula,
    telefono,
    direccion,
    aseguradora
):

    conn = get_db_connection()

    conn.execute('''
        UPDATE pacientes

        SET
            nombre = ?,
            apellido = ?,
            cedula = ?,
            telefono = ?,
            direccion = ?,
            aseguradora = ?

        WHERE id = ?
    ''', (
        nombre,
        apellido,
        cedula,
        telefono,
        direccion,
        aseguradora,
        id
    ))

    conn.commit()
    conn.close()


# =========================
# ELIMINAR PACIENTE
# =========================

def eliminar_paciente(id):

    conn = get_db_connection()

    conn.execute(
        'DELETE FROM pacientes WHERE id = ?',
        (id,)
    )

    conn.commit()
    conn.close()

# =========================
# PERFIL COMPLETO PACIENTE
# =========================

def obtener_paciente_completo(id):

    conn = get_db_connection()

    paciente = conn.execute(
        '''
        SELECT *
        FROM pacientes
        WHERE id = ?
        ''',
        (id,)
    ).fetchone()

    citas = conn.execute(
        '''
        SELECT citas.*,
               medicos.nombre AS medico

        FROM citas

        LEFT JOIN medicos
        ON citas.medico_id = medicos.id

        WHERE citas.paciente_id = ?

        ORDER BY citas.fecha DESC
        ''',
        (id,)
    ).fetchall()

    facturas = conn.execute(
        '''
        SELECT *
        FROM facturas

        WHERE paciente_id = ?

        ORDER BY fecha DESC
        ''',
        (id,)
    ).fetchall()

    historias = conn.execute(
        '''
        SELECT *
        FROM historias_clinicas

        WHERE paciente_id = ?

        ORDER BY fecha DESC
        ''',
        (id,)
    ).fetchall()

    conn.close()

    return {
        'paciente': paciente,
        'citas': citas,
        'facturas': facturas,
        'historias': historias
    }


# =========================
# CREAR HISTORIA CLINICA
# =========================

def crear_historia_clinica(
    paciente_id,
    diagnostico,
    tratamiento,
    observaciones,
    fecha
):

    conn = get_db_connection()

    conn.execute(
        '''
        INSERT INTO historias_clinicas
        (
            paciente_id,
            diagnostico,
            tratamiento,
            observaciones,
            fecha
        )

        VALUES (?, ?, ?, ?, ?)
        ''',
        (
            paciente_id,
            diagnostico,
            tratamiento,
            observaciones,
            fecha
        )
    )

    conn.commit()
    conn.close()