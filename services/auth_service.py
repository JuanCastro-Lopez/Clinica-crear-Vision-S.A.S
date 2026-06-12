from utils.db import get_db_connection


# =========================
# VALIDAR USUARIO
# =========================

def validar_usuario(
    correo,
    password
):

    conn = get_db_connection()

    usuario = conn.execute('''
        SELECT usuarios.id,
               usuarios.nombre,
               usuarios.correo,
               roles.nombre AS rol

        FROM usuarios

        JOIN roles
        ON usuarios.rol_id = roles.id

        WHERE usuarios.correo = ?
        AND usuarios.password = ?
    ''', (
        correo,
        password
    )).fetchone()

    conn.close()

    return usuario