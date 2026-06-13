from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import flash
from flask import send_file

from io import BytesIO

from reportlab.lib.pagesizes import letter

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors

from reportlab.lib.styles import getSampleStyleSheet

from utils.helpers import login_required

from services.factura_service import (

    obtener_facturas,
    obtener_factura_por_id,

    obtener_pacientes,

    crear_factura,

    generar_numero_factura,

    pagar_factura,
    anular_factura

)


factura_bp = Blueprint(

    'facturacion',
    __name__

)


# =========================
# LISTAR FACTURAS
# =========================

@factura_bp.route('/facturacion')
@login_required
def facturacion():

    pagina = request.args.get(

        'pagina',
        1,
        type=int

    )

    busqueda = request.args.get(

        'busqueda',
        ''

    )

    estado = request.args.get(

        'estado',
        ''

    )


    datos = obtener_facturas(

        pagina=pagina,

        busqueda=busqueda,

        estado=estado

    )


    return render_template(

        'facturacion/facturas.html',

        facturas=datos['facturas'],

        total=datos['total'],

        total_paginas=datos['paginas'],

        pagina=pagina,

        busqueda=busqueda,

        estado=estado,

        pagadas=datos['pagadas'],

        pendientes=datos['pendientes'],

        anuladas=datos['anuladas'],

        ingresos=datos['ingresos']

    )


# =========================
# GENERAR FACTURA
# =========================

@factura_bp.route(

    '/generar_factura',

    methods=['GET', 'POST']

)
@login_required
def generar_factura():

    pacientes = obtener_pacientes()

    numero_factura = generar_numero_factura()

    if request.method == 'POST':


        # =========================
        # VALIDAR PACIENTE
        # =========================

        paciente_id = request.form['paciente_id']

        if not paciente_id:

            flash(

                'Debe seleccionar un paciente.',

                'danger'

            )

            return redirect('/generar_factura')


        # =========================
        # CREAR FACTURA
        # =========================

        crear_factura(

            paciente_id,

            request.form['fecha'],

            request.form['subtotal'],

            request.form['iva'],

            request.form['total'],

            request.form['metodo_pago'],

            request.form['estado_pago'],

            request.form['eps'],

            request.form['observaciones']

        )

        flash(

            'Factura generada correctamente.',

            'success'

        )

        return redirect('/facturacion')


    return render_template(

        'facturacion/generar_factura.html',

        pacientes=pacientes,

        numero_factura=numero_factura

    )


# =========================
# VER FACTURA
# =========================

@factura_bp.route('/ver_factura/<int:id>')
@login_required
def ver_factura(id):

    factura = obtener_factura_por_id(id)

    if not factura:

        flash(

            'Factura no encontrada.',

            'danger'

        )

        return redirect('/facturacion')


    return render_template(

        'facturacion/ver_factura.html',

        factura=factura

    )


# =========================
# EXPORTAR PDF FACTURA
# =========================

@factura_bp.route('/pdf_factura/<int:id>')
@login_required
def pdf_factura(id):

    factura = obtener_factura_por_id(id)

    if not factura:

        flash(

            'Factura no encontrada.',

            'danger'

        )

        return redirect('/facturacion')


    # =========================
    # BUFFER PDF
    # =========================

    buffer = BytesIO()


    # =========================
    # DOCUMENTO PDF
    # =========================

    doc = SimpleDocTemplate(

        buffer,

        pagesize=letter,

        rightMargin=40,
        leftMargin=40,

        topMargin=40,
        bottomMargin=30

    )


    styles = getSampleStyleSheet()

    elementos = []


    # =========================
    # TITULO
    # =========================

    titulo = Paragraph(

        'CLÍNICA CREAR VISIÓN S.A.S',

        styles['Title']

    )

    elementos.append(titulo)

    elementos.append(Spacer(1, 20))


    subtitulo = Paragraph(

        f'Factura: {factura["numero_factura"]}',

        styles['Heading2']

    )

    elementos.append(subtitulo)

    elementos.append(Spacer(1, 20))


    # =========================
    # DATOS PACIENTE
    # =========================

    datos_paciente = [

        ['Paciente', f'{factura["nombre"]} {factura["apellido"]}'],

        ['Cédula', factura['cedula']],

        ['Teléfono', factura['telefono']],

        ['Correo', factura['correo']],

        ['Dirección', factura['direccion']],

        ['EPS', factura['eps_paciente']],

        ['Fecha Factura', factura['fecha']]

    ]


    tabla_paciente = Table(

        datos_paciente,

        colWidths=[150, 320]

    )


    tabla_paciente.setStyle(

        TableStyle([

            ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),

            ('GRID', (0, 0), (-1, -1), 1, colors.grey),

            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),

            ('BOTTOMPADDING', (0, 0), (-1, -1), 8)

        ])

    )

    elementos.append(tabla_paciente)

    elementos.append(Spacer(1, 25))


    # =========================
    # DETALLE FACTURA
    # =========================

    datos_factura = [

        ['Subtotal', f'$ {factura["subtotal"]}'],

        ['IVA', f'$ {factura["iva"]}'],

        ['Total', f'$ {factura["total"]}'],

        ['Método Pago', factura['metodo_pago']],

        ['Estado', factura['estado_pago']]

    ]


    tabla_factura = Table(

        datos_factura,

        colWidths=[180, 280]

    )


    tabla_factura.setStyle(

        TableStyle([

            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#dbeafe')),

            ('GRID', (0, 0), (-1, -1), 1, colors.grey),

            ('BOTTOMPADDING', (0, 0), (-1, -1), 8)

        ])

    )

    elementos.append(tabla_factura)

    elementos.append(Spacer(1, 25))


    # =========================
    # OBSERVACIONES
    # =========================

    observaciones = factura['observaciones']

    if not observaciones:

        observaciones = 'Sin observaciones registradas.'


    texto_observaciones = Paragraph(

        f'<b>Observaciones:</b><br/>{observaciones}',

        styles['BodyText']

    )

    elementos.append(texto_observaciones)


    # =========================
    # CONSTRUIR PDF
    # =========================

    doc.build(elementos)

    buffer.seek(0)


    # =========================
    # RETORNAR PDF
    # =========================

    return send_file(

        buffer,

        as_attachment=True,

        download_name=f'{factura["numero_factura"]}.pdf',

        mimetype='application/pdf'

    )


# =========================
# PAGAR FACTURA
# =========================

@factura_bp.route('/pagar_factura/<int:id>')
@login_required
def pagar(id):

    resultado = pagar_factura(id)

    if resultado:

        flash(

            'Factura pagada correctamente.',

            'success'

        )

    else:

        flash(

            'No se puede pagar esta factura.',

            'danger'

        )

    return redirect('/facturacion')


# =========================
# ANULAR FACTURA
# =========================

@factura_bp.route('/anular_factura/<int:id>')
@login_required
def anular(id):

    resultado = anular_factura(id)

    if resultado:

        flash(

            'Factura anulada correctamente.',

            'danger'

        )

    else:

        flash(

            'No se puede anular esta factura.',

            'warning'

        )

    return redirect('/facturacion')