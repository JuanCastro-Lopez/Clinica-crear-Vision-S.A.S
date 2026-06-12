from utils.db import get_db_connection


# =========================
# OBTENER PACIENTES
# =========================

def obtener_pacientes(

    pagina=1,
    por_pagina=10,

    busqueda='',
    estado='',
    eps=''

):

    conn = get_db_connection()

    offset = (pagina - 1) * por_pagina


    # =========================
    # QUERY BASE
    # =========================

    query = '''

        SELECT *

        FROM pacientes

        WHERE 1=1

    '''

    params = []


    # =========================
    # BÚSQUEDA
    # =========================

    if busqueda:

        query += '''

            AND (

                nombre LIKE ?
                OR apellido LIKE ?
                OR cedula LIKE ?

            )

        '''

        busqueda_like = f'%{busqueda}%'

        params.extend([

            busqueda_like,
            busqueda_like,
            busqueda_like

        ])


    # =========================
    # ESTADO
    # =========================

    if estado:

        query += '''

            AND estado = ?

        '''

        params.append(estado)


    # =========================
    # EPS
    # =========================

    if eps:

        query += '''

            AND eps = ?

        '''

        params.append(eps)


    # =========================
    # TOTAL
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
    # PAGINACIÓN
    # =========================

    query += '''

        ORDER BY id DESC

        LIMIT ?
        OFFSET ?

    '''

    params.extend([

        por_pagina,
        offset

    ])


    pacientes = conn.execute(

        query,
        params

    ).fetchall()


    conn.close()


    return {

        'pacientes': pacientes,

        'total': total,

        'paginas': (

            total + por_pagina - 1

        ) // por_pagina

    }


# =========================
# OBTENER PACIENTE POR ID
# =========================

def obtener_paciente_por_id(id):

    conn = get_db_connection()

    paciente = conn.execute(
        '''
        SELECT *
        FROM pacientes
        WHERE id = ?
        ''',
        (id,)
    ).fetchone()

    conn.close()

    return paciente


# =========================
# VALIDAR CÉDULA
# =========================

def validar_cedula(cedula):

    conn = get_db_connection()

    paciente = conn.execute(
        '''
        SELECT *
        FROM pacientes
        WHERE cedula = ?
        ''',
        (cedula,)
    ).fetchone()

    conn.close()

    return paciente


# =========================
# CREAR PACIENTE
# =========================

def crear_paciente(

    nombre,
    apellido,
    tipo_documento,
    cedula,
    fecha_nacimiento,
    genero,
    tipo_sangre,
    telefono,
    correo,
    direccion,
    ciudad,
    departamento,
    eps,
    tipo_afiliacion,
    contacto_emergencia,
    telefono_emergencia,
    alergias,
    antecedentes

):

    conn = get_db_connection()

    conn.execute(
        '''
        INSERT INTO pacientes
        (

            tipo_documento,
            cedula,
            nombre,
            apellido,
            fecha_nacimiento,
            genero,
            tipo_sangre,

            telefono,
            correo,
            direccion,
            ciudad,
            departamento,

            eps,
            tipo_afiliacion,

            contacto_emergencia,
            telefono_emergencia,

            alergias,
            antecedentes

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''',
        (

            tipo_documento,
            cedula,
            nombre,
            apellido,
            fecha_nacimiento,
            genero,
            tipo_sangre,

            telefono,
            correo,
            direccion,
            ciudad,
            departamento,

            eps,
            tipo_afiliacion,

            contacto_emergencia,
            telefono_emergencia,

            alergias,
            antecedentes

        )
    )

    conn.commit()
    conn.close()


# =========================
# ACTUALIZAR PACIENTE
# =========================

def actualizar_paciente(

    id,
    nombre,
    apellido,
    tipo_documento,
    cedula,
    fecha_nacimiento,
    genero,
    tipo_sangre,
    telefono,
    correo,
    direccion,
    ciudad,
    departamento,
    eps,
    tipo_afiliacion,
    contacto_emergencia,
    telefono_emergencia,
    alergias,
    antecedentes,
    estado

):

    conn = get_db_connection()

    conn.execute(
        '''
        UPDATE pacientes

        SET

            tipo_documento = ?,
            cedula = ?,
            nombre = ?,
            apellido = ?,
            fecha_nacimiento = ?,
            genero = ?,
            tipo_sangre = ?,

            telefono = ?,
            correo = ?,
            direccion = ?,
            ciudad = ?,
            departamento = ?,

            eps = ?,
            tipo_afiliacion = ?,

            contacto_emergencia = ?,
            telefono_emergencia = ?,

            alergias = ?,
            antecedentes = ?,

            estado = ?

        WHERE id = ?
        ''',
        (

            tipo_documento,
            cedula,
            nombre,
            apellido,
            fecha_nacimiento,
            genero,
            tipo_sangre,

            telefono,
            correo,
            direccion,
            ciudad,
            departamento,

            eps,
            tipo_afiliacion,

            contacto_emergencia,
            telefono_emergencia,

            alergias,
            antecedentes,

            estado,

            id

        )
    )

    conn.commit()
    conn.close()


# =========================
# ELIMINAR PACIENTE
# =========================

def eliminar_paciente(id):

    conn = get_db_connection()

    conn.execute(
        '''
        DELETE FROM pacientes
        WHERE id = ?
        ''',
        (id,)
    )

    conn.commit()
    conn.close()


# =========================
# PERFIL COMPLETO PACIENTE
# =========================

def obtener_paciente_completo(id):

    conn = get_db_connection()


    # =========================
    # PACIENTE
    # =========================

    paciente = conn.execute(
        '''
        SELECT *
        FROM pacientes
        WHERE id = ?
        ''',
        (id,)
    ).fetchone()


    # =========================
    # CITAS
    # =========================

    citas = conn.execute(
        '''
        SELECT

            citas.*,

            medicos.nombre
            || ' ' ||
            medicos.apellido
            AS medico

        FROM citas

        LEFT JOIN medicos
        ON citas.medico_id = medicos.id

        WHERE citas.paciente_id = ?

        ORDER BY citas.fecha DESC
        ''',
        (id,)
    ).fetchall()


    # =========================
    # FACTURAS
    # =========================

    facturas = conn.execute(
        '''
        SELECT *
        FROM facturas

        WHERE paciente_id = ?

        ORDER BY fecha DESC
        ''',
        (id,)
    ).fetchall()


    # =========================
    # HISTORIAS CLÍNICAS
    # =========================

    historias = conn.execute(
        '''
        SELECT *
        FROM historias_clinicas

        WHERE paciente_id = ?

        ORDER BY fecha DESC
        ''',
        (id,)
    ).fetchall()

    conn.close()

    return {

        'paciente': paciente,
        'citas': citas,
        'facturas': facturas,
        'historias': historias

    }


# =========================
# CREAR HISTORIA CLÍNICA
# =========================

def crear_historia_clinica(

    paciente_id,
    diagnostico,
    tratamiento,
    observaciones,
    fecha

):

    conn = get_db_connection()

    conn.execute(
        '''
        INSERT INTO historias_clinicas
        (

            paciente_id,
            diagnostico,
            tratamiento,
            observaciones,
            fecha

        )

        VALUES (?, ?, ?, ?, ?)
        ''',
        (

            paciente_id,
            diagnostico,
            tratamiento,
            observaciones,
            fecha

        )
    )

    conn.commit()
    conn.close()