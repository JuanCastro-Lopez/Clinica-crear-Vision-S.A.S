from utils.db import get_db_connection


# =========================
# GENERAR NUMERO FACTURA
# =========================

def generar_numero_factura():

    conn = get_db_connection()

    ultima = conn.execute('''
        SELECT id
        FROM facturas
        ORDER BY id DESC
        LIMIT 1
    ''').fetchone()

    conn.close()

    if ultima:

        numero = ultima['id'] + 1

    else:

        numero = 1

    return f'FAC-2026-{numero:04d}'


# =========================
# OBTENER FACTURAS
# =========================

def obtener_facturas():

    conn = get_db_connection()

    facturas = conn.execute('''
        SELECT

            facturas.id,

            facturas.numero_factura,

            facturas.fecha,

            facturas.subtotal,

            facturas.iva,

            facturas.total,

            facturas.metodo_pago,

            facturas.estado_pago,

            facturas.eps,

            pacientes.nombre,

            pacientes.apellido

        FROM facturas

        JOIN pacientes
        ON facturas.paciente_id = pacientes.id

        ORDER BY facturas.id DESC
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
    subtotal,
    iva,
    total,
    metodo_pago,
    estado_pago,
    eps,
    observaciones

):

    numero_factura = generar_numero_factura()

    conn = get_db_connection()

    conn.execute('''
        INSERT INTO facturas
        (

            paciente_id,

            numero_factura,

            fecha,

            subtotal,

            iva,

            total,

            metodo_pago,

            estado_pago,

            eps,

            observaciones

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

    ''', (

        paciente_id,

        numero_factura,

        fecha,

        subtotal,

        iva,

        total,

        metodo_pago,

        estado_pago,

        eps,

        observaciones

    ))

    conn.commit()
    conn.close()