from utils.db import get_db_connection


# =========================
# OBTENER MEDICAMENTOS
# =========================

def obtener_medicamentos():

    conn = get_db_connection()

    medicamentos = conn.execute(
        'SELECT * FROM medicamentos'
    ).fetchall()

    conn.close()

    return medicamentos


# =========================
# OBTENER MEDICAMENTO POR ID
# =========================

def obtener_medicamento_por_id(id):

    conn = get_db_connection()

    medicamento = conn.execute(
        'SELECT * FROM medicamentos WHERE id = ?',
        (id,)
    ).fetchone()

    conn.close()

    return medicamento


# =========================
# REGISTRAR MEDICAMENTO
# =========================

def registrar_medicamento(
    nombre,
    descripcion,
    stock,
    fecha_vencimiento
):

    conn = get_db_connection()

    conn.execute('''
        INSERT INTO medicamentos
        (
            nombre,
            descripcion,
            stock,
            fecha_vencimiento
        )

        VALUES (?, ?, ?, ?)
    ''', (
        nombre,
        descripcion,
        stock,
        fecha_vencimiento
    ))

    conn.commit()
    conn.close()


# =========================
# REGISTRAR MOVIMIENTO
# =========================

def registrar_movimiento(
    medicamento_id,
    tipo,
    cantidad,
    fecha
):

    conn = get_db_connection()

    conn.execute('''
        INSERT INTO movimientos_inventario
        (
            medicamento_id,
            tipo,
            cantidad,
            fecha
        )

        VALUES (?, ?, ?, ?)
    ''', (
        medicamento_id,
        tipo,
        cantidad,
        fecha
    ))

    conn.commit()
    conn.close()


# =========================
# SALIDA MEDICAMENTO
# =========================

def salida_medicamento(
    medicamento_id,
    cantidad,
    fecha
):

    conn = get_db_connection()

    medicamento = conn.execute(
        'SELECT * FROM medicamentos WHERE id = ?',
        (medicamento_id,)
    ).fetchone()

    if medicamento['stock'] < int(cantidad):

        conn.close()

        return False

    nuevo_stock = medicamento['stock'] - int(cantidad)

    conn.execute('''
        UPDATE medicamentos

        SET stock = ?

        WHERE id = ?
    ''', (
        nuevo_stock,
        medicamento_id
    ))

    conn.execute('''
        INSERT INTO movimientos_inventario
        (
            medicamento_id,
            tipo,
            cantidad,
            fecha
        )

        VALUES (?, ?, ?, ?)
    ''', (
        medicamento_id,
        'SALIDA',
        cantidad,
        fecha
    ))

    conn.commit()
    conn.close()

    return True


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