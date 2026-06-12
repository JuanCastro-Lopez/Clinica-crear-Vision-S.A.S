from utils.db import get_db_connection


# =========================
# OBTENER HISTORIAS
# =========================

def obtener_historias_por_paciente(
    paciente_id
):

    conn = get_db_connection()

    historias = conn.execute('''
        SELECT * FROM historias_clinicas

        WHERE paciente_id = ?

        ORDER BY id DESC
    ''', (
        paciente_id,
    )).fetchall()

    conn.close()

    return historias


# =========================
# CREAR HISTORIA
# =========================

def crear_historia(
    paciente_id,
    diagnostico,
    tratamiento,
    observaciones,
    fecha
):

    conn = get_db_connection()

    conn.execute('''
        INSERT INTO historias_clinicas
        (
            paciente_id,
            diagnostico,
            tratamiento,
            observaciones,
            fecha
        )

        VALUES (?, ?, ?, ?, ?)
    ''', (
        paciente_id,
        diagnostico,
        tratamiento,
        observaciones,
        fecha
    ))

    conn.commit()
    conn.close()