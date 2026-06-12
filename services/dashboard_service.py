from utils.db import get_db_connection


# =========================
# TOTAL PACIENTES
# =========================

def total_pacientes():

    conn = get_db_connection()

    total = conn.execute(
        'SELECT COUNT(*) AS total FROM pacientes'
    ).fetchone()

    conn.close()

    return total['total']


# =========================
# TOTAL CITAS
# =========================

def total_citas():

    conn = get_db_connection()

    total = conn.execute(
        'SELECT COUNT(*) AS total FROM citas'
    ).fetchone()

    conn.close()

    return total['total']


# =========================
# TOTAL MEDICAMENTOS
# =========================

def total_medicamentos():

    conn = get_db_connection()

    total = conn.execute(
        'SELECT COUNT(*) AS total FROM medicamentos'
    ).fetchone()

    conn.close()

    return total['total']


# =========================
# TOTAL FACTURAS
# =========================

def total_facturas():

    conn = get_db_connection()

    total = conn.execute(
        'SELECT COUNT(*) AS total FROM facturas'
    ).fetchone()

    conn.close()

    return total['total']


# =========================
# STOCK BAJO
# =========================

def stock_bajo():

    conn = get_db_connection()

    medicamentos = conn.execute('''
        SELECT * FROM medicamentos

        WHERE stock <= 5
    ''').fetchall()

    conn.close()

    return medicamentos