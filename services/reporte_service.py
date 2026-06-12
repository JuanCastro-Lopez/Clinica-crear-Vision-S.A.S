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
        SELECT * FROM medicamentos
        WHERE stock <= 5
    ''').fetchall()

    conn.close()

    return medicamentos