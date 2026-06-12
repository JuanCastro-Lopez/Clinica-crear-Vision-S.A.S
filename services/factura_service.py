from utils.db import get_db_connection


# =========================
# OBTENER FACTURAS
# =========================

def obtener_facturas():

    conn = get_db_connection()

    facturas = conn.execute('''
        SELECT facturas.id,
               pacientes.nombre,
               pacientes.apellido,
               facturas.fecha,
               facturas.total

        FROM facturas

        JOIN pacientes
        ON facturas.paciente_id = pacientes.id
    ''').fetchall()

    conn.close()

    return facturas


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
# CREAR FACTURA
# =========================

def crear_factura(
    paciente_id,
    fecha,
    total
):

    conn = get_db_connection()

    conn.execute('''
        INSERT INTO facturas
        (
            paciente_id,
            fecha,
            total
        )

        VALUES (?, ?, ?)
    ''', (
        paciente_id,
        fecha,
        total
    ))

    conn.commit()
    conn.close()