from utils.db import get_db_connection


# =========================
# TOTAL PACIENTES
# =========================

def obtener_total_pacientes():

    conn = get_db_connection()

    total = conn.execute(
        'SELECT COUNT(*) AS total FROM pacientes'
    ).fetchone()

    conn.close()

    return total['total']


# =========================
# TOTAL CITAS
# =========================

def obtener_total_citas():

    conn = get_db_connection()

    total = conn.execute(
        'SELECT COUNT(*) AS total FROM citas'
    ).fetchone()

    conn.close()

    return total['total']


# =========================
# TOTAL INGRESOS
# =========================

def obtener_total_ingresos():

    conn = get_db_connection()

    total = conn.execute('''
        SELECT SUM(total) AS total
        FROM facturas
    ''').fetchone()

    conn.close()

    if total['total'] is None:
        return 0

    return total['total']


# =========================
# STOCK BAJO
# =========================

def obtener_stock_bajo():

    conn = get_db_connection()

    medicamentos = conn.execute('''
        SELECT *
        FROM medicamentos
        WHERE stock <= 5
    ''').fetchall()

    conn.close()

    return medicamentos


# =========================
# CITAS POR ESTADO
# =========================

def citas_por_estado():

    conn = get_db_connection()

    datos = conn.execute('''
        SELECT
            estado,
            COUNT(*) AS total
        FROM citas
        GROUP BY estado
    ''').fetchall()

    conn.close()

    return datos


# =========================
# FACTURAS POR MES
# =========================

def facturas_por_mes():

    conn = get_db_connection()

    datos = conn.execute('''
        SELECT
            strftime('%m', fecha) AS mes,
            SUM(total) AS total
        FROM facturas
        GROUP BY mes
        ORDER BY mes
    ''').fetchall()

    conn.close()

    return datos


# =========================
# FACTURAS POR ESTADO
# =========================

def facturas_por_estado():

    conn = get_db_connection()

    datos = conn.execute('''
        SELECT
            estado_pago,
            COUNT(*) AS total
        FROM facturas
        GROUP BY estado_pago
    ''').fetchall()

    conn.close()

    return datos


# =========================
# TOTAL PACIENTES
# =========================

def obtener_total_pacientes():

    conn = get_db_connection()

    total = conn.execute(
        '''
        SELECT COUNT(*) AS total
        FROM pacientes
        '''
    ).fetchone()

    conn.close()

    return total['total']


# =========================
# TOTAL CITAS
# =========================

def obtener_total_citas():

    conn = get_db_connection()

    total = conn.execute(
        '''
        SELECT COUNT(*) AS total
        FROM citas
        '''
    ).fetchone()

    conn.close()

    return total['total']


# =========================
# TOTAL INGRESOS
# =========================

def obtener_total_ingresos():

    conn = get_db_connection()

    total = conn.execute(
        '''
        SELECT SUM(total) AS total
        FROM facturas
        '''
    ).fetchone()

    conn.close()

    if total['total'] is None:
        return 0

    return total['total']


# =========================
# STOCK BAJO
# =========================

def obtener_stock_bajo():

    conn = get_db_connection()

    medicamentos = conn.execute(
        '''
        SELECT *
        FROM medicamentos
        WHERE stock <= 5
        '''
    ).fetchall()

    conn.close()

    return medicamentos


# =========================
# CITAS POR ESTADO
# =========================

def citas_por_estado():

    conn = get_db_connection()

    datos = conn.execute(
        '''
        SELECT
            estado,
            COUNT(*) AS total
        FROM citas
        GROUP BY estado
        '''
    ).fetchall()

    conn.close()

    return datos


# =========================
# FACTURAS POR MES
# =========================

def facturas_por_mes():

    conn = get_db_connection()

    datos = conn.execute(
        '''
        SELECT
            strftime('%m', fecha) AS mes,
            SUM(total) AS total
        FROM facturas
        GROUP BY mes
        ORDER BY mes
        '''
    ).fetchall()

    conn.close()

    return datos


# =========================
# FACTURAS POR ESTADO
# =========================

def facturas_por_estado():

    conn = get_db_connection()

    datos = conn.execute(
        '''
        SELECT
            estado_pago,
            COUNT(*) AS total
        FROM facturas
        GROUP BY estado_pago
        '''
    ).fetchall()

    conn.close()

    return datos


# =========================
# FILTRAR CITAS
# =========================

def citas_filtradas(estado=None):

    conn = get_db_connection()

    query = '''
        SELECT *
        FROM citas
    '''

    params = []


    if estado:

        query += '''
            WHERE estado = ?
        '''

        params.append(estado)


    query += '''
        ORDER BY id DESC
    '''

    datos = conn.execute(
        query,
        params
    ).fetchall()

    conn.close()

    return datos


# =========================
# ULTIMOS PACIENTES
# =========================

def ultimos_pacientes():

    conn = get_db_connection()

    datos = conn.execute(
        '''
        SELECT *
        FROM pacientes
        ORDER BY id DESC
        LIMIT 5
        '''
    ).fetchall()

    conn.close()

    return datos


# =========================
# ULTIMAS CITAS
# =========================

def ultimas_citas():

    conn = get_db_connection()

    datos = conn.execute(
        '''
        SELECT *
        FROM citas
        ORDER BY id DESC
        LIMIT 5
        '''
    ).fetchall()

    conn.close()

    return datos


# =========================
# ULTIMAS FACTURAS
# =========================

def ultimas_facturas():

    conn = get_db_connection()

    datos = conn.execute(
        '''
        SELECT *
        FROM facturas
        ORDER BY id DESC
        LIMIT 5
        '''
    ).fetchall()

    conn.close()

    return datos


# =========================
# TODAS LAS FACTURAS
# =========================

def obtener_facturas():

    conn = get_db_connection()

    datos = conn.execute(
        '''
        SELECT *
        FROM facturas
        ORDER BY id DESC
        '''
    ).fetchall()

    conn.close()

    return datos


# =========================
# TODAS LAS CITAS
# =========================

def obtener_citas():

    conn = get_db_connection()

    datos = conn.execute(
        '''
        SELECT *
        FROM citas
        ORDER BY id DESC
        '''
    ).fetchall()

    conn.close()

    return datos


# =========================
# TODOS LOS PACIENTES
# =========================

def obtener_pacientes():

    conn = get_db_connection()

    datos = conn.execute(
        '''
        SELECT *
        FROM pacientes
        ORDER BY id DESC
        '''
    ).fetchall()

    conn.close()

    return datos