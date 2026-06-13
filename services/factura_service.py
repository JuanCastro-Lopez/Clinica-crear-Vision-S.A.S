from utils.db import get_db_connection


# =========================
# GENERAR NUMERO FACTURA
# =========================

def generar_numero_factura():

    conn = get_db_connection()

    ultima = conn.execute(

        '''
        SELECT id
        FROM facturas
        ORDER BY id DESC
        LIMIT 1
        '''

    ).fetchone()

    conn.close()

    if ultima:

        numero = ultima['id'] + 1

    else:

        numero = 1

    return f'FAC-2026-{numero:04d}'


# =========================
# OBTENER FACTURAS
# =========================

def obtener_facturas(

    pagina=1,
    por_pagina=10,

    busqueda='',
    estado=''

):

    conn = get_db_connection()

    offset = (pagina - 1) * por_pagina


    # =========================
    # QUERY BASE
    # =========================

    query = '''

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

            facturas.observaciones,

            pacientes.nombre,

            pacientes.apellido,

            pacientes.cedula,

            pacientes.telefono,

            pacientes.correo

        FROM facturas

        JOIN pacientes
        ON facturas.paciente_id = pacientes.id

        WHERE 1=1

    '''

    params = []


    # =========================
    # BUSQUEDA
    # =========================

    if busqueda:

        query += '''

            AND (

                pacientes.nombre LIKE ?
                OR pacientes.apellido LIKE ?
                OR pacientes.cedula LIKE ?
                OR facturas.numero_factura LIKE ?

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
    # FILTRO ESTADO
    # =========================

    if estado:

        query += '''

            AND facturas.estado_pago = ?

        '''

        params.append(estado)


    # =========================
    # TOTAL FACTURAS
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

    pagadas = conn.execute(

        '''

        SELECT COUNT(*)

        FROM facturas

        WHERE estado_pago = 'Pagada'

        '''

    ).fetchone()[0]


    pendientes = conn.execute(

        '''

        SELECT COUNT(*)

        FROM facturas

        WHERE estado_pago = 'Pendiente'

        '''

    ).fetchone()[0]


    anuladas = conn.execute(

        '''

        SELECT COUNT(*)

        FROM facturas

        WHERE estado_pago = 'Anulada'

        '''

    ).fetchone()[0]


    ingresos = conn.execute(

        '''

        SELECT
        COALESCE(SUM(total), 0)

        FROM facturas

        WHERE estado_pago = 'Pagada'

        '''

    ).fetchone()[0]


    # =========================
    # PAGINACION
    # =========================

    query += '''

        ORDER BY facturas.id DESC

        LIMIT ?
        OFFSET ?

    '''

    params.extend([

        por_pagina,
        offset

    ])


    facturas = conn.execute(

        query,
        params

    ).fetchall()

    conn.close()


    return {

        'facturas': facturas,

        'total': total,

        'paginas': (

            total + por_pagina - 1

        ) // por_pagina,

        'pagadas': pagadas,

        'pendientes': pendientes,

        'anuladas': anuladas,

        'ingresos': ingresos

    }


# =========================
# OBTENER FACTURA POR ID
# =========================

def obtener_factura_por_id(id):

    conn = get_db_connection()

    factura = conn.execute(

        '''

        SELECT

            facturas.*,

            pacientes.nombre,

            pacientes.apellido,

            pacientes.cedula,

            pacientes.telefono,

            pacientes.correo,

            pacientes.direccion,

            pacientes.eps AS eps_paciente

        FROM facturas

        JOIN pacientes
        ON facturas.paciente_id = pacientes.id

        WHERE facturas.id = ?

        ''',

        (id,)

    ).fetchone()

    conn.close()

    return factura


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

    conn.execute(

        '''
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

        ''',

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

    )

    conn.commit()
    conn.close()


# =========================
# PAGAR FACTURA
# =========================

def pagar_factura(id):

    conn = get_db_connection()

    factura = conn.execute(

        '''

        SELECT estado_pago

        FROM facturas

        WHERE id = ?

        ''',

        (id,)

    ).fetchone()


    # =========================
    # VALIDAR
    # =========================

    if not factura:

        conn.close()
        return False


    if factura['estado_pago'] == 'Pagada':

        conn.close()
        return False


    if factura['estado_pago'] == 'Anulada':

        conn.close()
        return False


    # =========================
    # ACTUALIZAR
    # =========================

    conn.execute(

        '''

        UPDATE facturas

        SET estado_pago = 'Pagada'

        WHERE id = ?

        ''',

        (id,)

    )

    conn.commit()
    conn.close()

    return True


# =========================
# ANULAR FACTURA
# =========================

def anular_factura(id):

    conn = get_db_connection()

    factura = conn.execute(

        '''

        SELECT estado_pago

        FROM facturas

        WHERE id = ?

        ''',

        (id,)

    ).fetchone()


    # =========================
    # VALIDAR
    # =========================

    if not factura:

        conn.close()
        return False


    if factura['estado_pago'] == 'Pagada':

        conn.close()
        return False


    if factura['estado_pago'] == 'Anulada':

        conn.close()
        return False


    # =========================
    # ACTUALIZAR
    # =========================

    conn.execute(

        '''

        UPDATE facturas

        SET estado_pago = 'Anulada'

        WHERE id = ?

        ''',

        (id,)

    )

    conn.commit()
    conn.close()

    return True