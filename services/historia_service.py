from utils.db import get_db_connection


# =========================
# OBTENER HISTORIAS
# =========================

def obtener_historias_por_paciente(
    paciente_id
):

    conn = get_db_connection()

    historias = conn.execute(

        '''
        SELECT *

        FROM historias_clinicas

        WHERE paciente_id = ?

        ORDER BY fecha DESC
        ''',

        (paciente_id,)

    ).fetchall()

    conn.close()

    return historias


# =========================
# CREAR HISTORIA
# =========================

def crear_historia(

    cita_id,
    paciente_id,
    medico_id,

    motivo_consulta,
    enfermedad_actual,

    diagnostico,
    tratamiento,
    observaciones,

    peso,
    altura,
    temperatura,

    presion_arterial,
    frecuencia_cardiaca,

    fecha

):

    conn = get_db_connection()

    conn.execute(

        '''
        INSERT INTO historias_clinicas (

            cita_id,
            paciente_id,
            medico_id,

            motivo_consulta,
            enfermedad_actual,

            diagnostico,
            tratamiento,
            observaciones,

            peso,
            altura,
            temperatura,

            presion_arterial,
            frecuencia_cardiaca,

            fecha

        )

        VALUES (

            ?, ?, ?, ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?, ?

        )
        ''',

        (

            cita_id,
            paciente_id,
            medico_id,

            motivo_consulta,
            enfermedad_actual,

            diagnostico,
            tratamiento,
            observaciones,

            peso,
            altura,
            temperatura,

            presion_arterial,
            frecuencia_cardiaca,

            fecha

        )

    )

    conn.commit()

    conn.close()