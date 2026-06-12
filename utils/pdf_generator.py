from reportlab.platypus import (

    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image

)

from reportlab.lib import colors

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.lib.pagesizes import letter

from reportlab.lib.enums import TA_CENTER

from reportlab.lib.styles import ParagraphStyle

from reportlab.platypus.flowables import HRFlowable

from datetime import datetime

import os


# =========================
# GENERAR REPORTE PDF
# =========================

def generar_reporte_pdf(

    total_pacientes,
    total_citas,
    total_ingresos,

    facturas,
    stock_bajo

):


    # =========================
    # CREAR CARPETA PDFS
    # =========================

    os.makedirs(
        'static/pdfs',
        exist_ok=True
    )


    # =========================
    # NOMBRE ARCHIVO
    # =========================

    nombre_archivo = (
        f'reporte_'
        f'{datetime.now().strftime("%Y%m%d%H%M%S")}.pdf'
    )

    ruta = f'static/pdfs/{nombre_archivo}'


    # =========================
    # DOCUMENTO
    # =========================

    doc = SimpleDocTemplate(

        ruta,

        pagesize=letter,

        rightMargin=35,
        leftMargin=35,

        topMargin=30,
        bottomMargin=30

    )


    # =========================
    # ESTILOS
    # =========================

    styles = getSampleStyleSheet()

    elementos = []


    # =========================
    # ESTILO CORPORATIVO
    # =========================

    titulo_style = ParagraphStyle(

        'TituloStyle',

        parent=styles['Title'],

        fontName='Helvetica-Bold',

        fontSize=24,

        leading=30,

        alignment=TA_CENTER,

        textColor=colors.HexColor('#0B5394')

    )


    subtitulo_style = ParagraphStyle(

        'SubtituloStyle',

        parent=styles['Heading2'],

        fontName='Helvetica',

        fontSize=12,

        leading=20,

        alignment=TA_CENTER,

        textColor=colors.HexColor('#5F6368')

    )


    seccion_style = ParagraphStyle(

        'SeccionStyle',

        parent=styles['Heading2'],

        fontName='Helvetica-Bold',

        fontSize=15,

        leading=22,

        textColor=colors.HexColor('#0B5394')

    )


    # =========================
    # HEADER CORPORATIVO
    # =========================

    try:

        logo = Image(
            'static/img/logo.png',
            width=200,
            height=140
        )

        logo.hAlign = 'CENTER'

        elementos.append(logo)

        elementos.append(
            Spacer(1, 10)
        )

    except:
        pass


    titulo = Paragraph(

        "CREARVISION ERP CLÍNICO",

        titulo_style

    )

    elementos.append(titulo)


    subtitulo = Paragraph(

        "Sistema Administrativo y Gestión Clínica",

        subtitulo_style

    )

    elementos.append(subtitulo)

    elementos.append(
        Spacer(1, 12)
    )


    linea = HRFlowable(

        width="100%",

        thickness=2,

        color=colors.HexColor('#0B5394')

    )

    elementos.append(linea)

    elementos.append(
        Spacer(1, 20)
    )


    # =========================
    # INFORMACION GENERAL
    # =========================

    fecha = Paragraph(

        f"""
        <b>Fecha de generación:</b>
        {datetime.now().strftime("%d/%m/%Y %H:%M")}
        """,

        styles['BodyText']

    )

    elementos.append(fecha)

    elementos.append(
        Spacer(1, 20)
    )


    # =========================
    # TITULO KPIS
    # =========================

    titulo_kpi = Paragraph(

        "RESUMEN EJECUTIVO",

        seccion_style

    )

    elementos.append(titulo_kpi)

    elementos.append(
        Spacer(1, 12)
    )


    # =========================
    # TABLA KPI
    # =========================

    datos_kpi = [

        ['Indicador', 'Resultado'],

        ['Pacientes Registrados', total_pacientes],

        ['Citas Registradas', total_citas],

        ['Ingresos Totales', f'${total_ingresos}']

    ]


    tabla_kpi = Table(

        datos_kpi,

        colWidths=[300, 180]

    )


    tabla_kpi.setStyle(

        TableStyle([

            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0B5394')),

            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),

            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),

            ('FONTSIZE', (0, 0), (-1, 0), 12),

            ('BOTTOMPADDING', (0, 0), (-1, 0), 14),

            ('TOPPADDING', (0, 0), (-1, 0), 14),

            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F8FAFC')),

            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#DADCE0')),

            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),

            ('BOTTOMPADDING', (0, 1), (-1, -1), 10),

            ('TOPPADDING', (0, 1), (-1, -1), 10)

        ])

    )


    elementos.append(tabla_kpi)

    elementos.append(
        Spacer(1, 30)
    )


    # =========================
    # FACTURACION
    # =========================

    titulo_facturas = Paragraph(

        "FACTURACIÓN RECIENTE",

        seccion_style

    )

    elementos.append(titulo_facturas)

    elementos.append(
        Spacer(1, 12)
    )


    datos_facturas = [

        ['ID', 'Total', 'Estado']

    ]


    for factura in facturas[:10]:

        datos_facturas.append([

            factura['id'],

            f"${factura['total']}",

            factura['estado_pago']

        ])


    tabla_facturas = Table(

        datos_facturas,

        colWidths=[100, 180, 200]

    )


    tabla_facturas.setStyle(

        TableStyle([

            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#198754')),

            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),

            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),

            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),

            ('TOPPADDING', (0, 0), (-1, 0), 12),

            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#DADCE0')),

            ('BACKGROUND', (0, 1), (-1, -1), colors.white),

            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [

                colors.white,
                colors.HexColor('#F8FAFC')

            ])

        ])

    )


    elementos.append(tabla_facturas)

    elementos.append(
        Spacer(1, 30)
    )


    # =========================
    # STOCK CRITICO
    # =========================

    titulo_stock = Paragraph(

        "MEDICAMENTOS CON STOCK CRÍTICO",

        seccion_style

    )

    elementos.append(titulo_stock)

    elementos.append(
        Spacer(1, 12)
    )


    datos_stock = [

        ['Medicamento', 'Stock']

    ]


    for medicamento in stock_bajo:

        datos_stock.append([

            medicamento['nombre'],

            medicamento['stock']

        ])


    tabla_stock = Table(

        datos_stock,

        colWidths=[350, 130]

    )


    tabla_stock.setStyle(

        TableStyle([

            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#DC3545')),

            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),

            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),

            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),

            ('TOPPADDING', (0, 0), (-1, 0), 12),

            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#DADCE0')),

            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [

                colors.white,
                colors.HexColor('#FFF5F5')

            ])

        ])

    )


    elementos.append(tabla_stock)

    elementos.append(
        Spacer(1, 40)
    )


    # =========================
    # FOOTER
    # =========================

    footer_line = HRFlowable(

        width="100%",

        thickness=1,

        color=colors.HexColor('#DADCE0')

    )

    elementos.append(footer_line)

    elementos.append(
        Spacer(1, 10)
    )


    footer = Paragraph(

        """
        <b>CrearVision ERP Clínico</b><br/>
        Documento generado automáticamente por el sistema.<br/>
        Uso administrativo y confidencial.
        """,

        subtitulo_style

    )

    elementos.append(footer)


    # =========================
    # GENERAR PDF
    # =========================

    doc.build(elementos)


    return ruta