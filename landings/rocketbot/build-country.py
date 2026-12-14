"""Genera las versiones por país de la landing de Rocketbot.

Parte de index.html (versión base) y crea, para cada país:
  - index-ec.html / index-mx.html          (página completa, para revisar)
  - elementor-rocketbot-ec.html / -mx.html (código para el widget HTML de Elementor)

Solo cambia lo propio de cada país: textos de ubicación, moneda y formato
de números de la calculadora, identificación tributaria (RUC / RFC), tipo de
sociedad en los ejemplos, idioma del documento y datos estructurados.

Uso:  python3 build-country.py
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = open(os.path.join(HERE, 'index.html'), encoding='utf-8').read()

COMMON = [
    # Hero y SEO
    ('<p class="kicker rv">Rocketbot en Colombia, Ecuador y México · Robots de software e IA</p>',
     '<p class="kicker rv">Rocketbot en {PAIS} · Robots de software e IA</p>'),
    ('<title>Rocketbot en Colombia, Ecuador y México: robots e IA | IAC</title>',
     '<title>Rocketbot en {PAIS}: robots de software e IA | IAC</title>'),
    ('IAC la distribuye e implementa en Colombia, Ecuador y México.', 'IAC la distribuye e implementa en {PAIS}.'),
    ('"areaServed": [{"@type": "Country", "name": "CO"}, {"@type": "Country", "name": "EC"}, {"@type": "Country", "name": "MX"}],',
     '"areaServed": [{"@type": "Country", "name": "{ISO}"}],'),
    ('<html lang="es-CO">', '<html lang="{LANG}">'),
    ('<meta property="og:locale" content="es_CO">', '<meta property="og:locale" content="{OGL}">'),
    ("new Intl.NumberFormat('es-CO',", "new Intl.NumberFormat('{LANG}',"),
    # Identificación tributaria y sociedades en los ejemplos
    ('extrae NIT, valor y fecha', 'extrae {TAX}, valor y fecha'),
    ('<li><span>NIT</span><b>900.123.456-7</b></li>', '<li><span>{TAX}</span><b>{TAXID}</b></li>'),
    ('<div class="fr r1"><label>NIT</label>', '<div class="fr r1"><label>{TAX}</label>'),
    ('<p class="fmsg">NIT incompleto</p>', '<p class="fmsg">{TAX} incompleto</p>'),
    ("'Factura #4907 con NIT inválido, derivada a una persona'", "'Factura #4907 con {TAX} inválido, derivada a una persona'"),
    ('Acme S.A.S.', 'Acme {SOC}'),
    ('Lumen Ltda.', 'Lumen {SOC2}'),
    # Montos de ejemplo
    ('<br>$ 8,2 M</div>', '<br>{AMT_SHORT}</div>'),
    ('<li><span>Total</span><b>$ 8.200.000</b></li>', '<li><span>Total</span><b>{AMT}</b></li>'),
    ('<span class="inp">$ 8.200.000</span>', '<span class="inp">{AMT}</span>'),
]

def P(t):  # texto de un proceso dentro de la lista de una industria
    return '<span>' + t + '</span></li>'


COUNTRIES = {
    'co': {
        'PAIS': 'Colombia', 'ISO': 'CO', 'LANG': 'es-CO', 'OGL': 'es_CO',
        'TAX': 'NIT', 'TAXID': '900.123.456-7', 'SOC': 'S.A.S.', 'SOC2': 'Ltda.',
        'AMT_SHORT': '$ 8,2 M', 'AMT': '$ 8.200.000',
        'extra': [
            # CTA del hero: agenda una asesoría → sección con ID CSS "agendar"
            ('<a class="btn btn-primary magnetic" href="#diagnostico" data-ev="cta_hero_click" data-ev-cta="primario">Encuentra tus primeros 5 procesos para automatizar',
             '<a class="btn btn-primary magnetic" href="#agendar" data-ev="cta_hero_click" data-ev-cta="primario">Agenda una asesoría'),
            ('IAC la distribuye e implementa en Colombia.', 'IAC la distribuye e implementa en Colombia, con equipos en Bogotá y Medellín.'),
            # Contexto colombiano
            ('Copiar datos de un correo al ERP, descargar reportes de tres portales, revisar facturas una por una: trabajo necesario, repetitivo y propenso a errores, hecho por personas que podrían atender clientes, analizar o decidir.',
             'Copiar datos de un correo al ERP, descargar reportes de la DIAN y de tres bancos, revisar facturas electrónicas una por una: trabajo repetitivo y propenso a errores, hecho por personas que podrían atender clientes o decidir.'),
            ('<span class="r-d">Factura #4821 registrada en SAP</span>', '<span class="r-d">Factura electrónica #4821 registrada en SAP</span>'),
            ("['Factura #4822 registrada en SAP']", "['Factura electrónica #4822 validada y registrada en SAP']"),
            ('<h2 class="kicker rv" id="k-ind">Automatización de procesos por industria</h2>',
             '<h2 class="kicker rv" id="k-ind">Automatización de procesos por industria en Colombia</h2>'),
            # Telecomunicaciones
            ('Cada activación, portabilidad o reclamo pasa por cinco pantallas antes de resolverse.',
             'Cada portabilidad, activación o PQR pasa por cinco pantallas antes de resolverse.'),
            ('Clientes esperando, ejecutivos saturados y reclamos que escalan.',
             'PQR que se vencen, usuarios que escalan su queja a la SIC y ejecutivos saturados.'),
            (P('Activaciones y portabilidad entre sistemas.'), P('Portabilidad numérica y activaciones entre CRM, facturación y red.')),
            (P('Conciliación de pagos y reconexión de servicios.'), P('Conciliación de recaudos con bancos y corresponsales, y reconexión de servicios.')),
            (P('Apoyo a ejecutivos de servicio: el robot reúne la información del cliente mientras atienden.'),
             P('Respuesta a PQR dentro de los plazos de la CRC, con la información del usuario reunida por el robot.')),
            # Seguros
            ('Una póliza o un siniestro no deberían esperar a que alguien tenga tiempo de digitarlos.',
             'Una póliza, un siniestro o una reclamación de SOAT no deberían esperar a que alguien tenga tiempo de digitarlos.'),
            ('Renovaciones que se pierden, SLA incumplidos y clientes que no vuelven.',
             'Renovaciones que se pierden, reportes a la Superfinanciera fuera de tiempo y clientes que no vuelven.'),
            (P('Emisión, renovación y migración de pólizas.'), P('Expedición, renovación y migración de pólizas, incluido SOAT.')),
            (P('Recepción y validación de siniestros con documentos leídos por IA.'), P('Radicación y validación de siniestros con soportes leídos por IA.')),
            (P('Intercambio de archivos con bancos, aliados y proveedores.'), P('Conciliación de primas y reportes regulatorios con bancos, intermediarios y aliados.')),
            # Retail
            ('En temporada alta, el equipo que procesa devoluciones a mano se convierte en el cuello de botella.',
             'En días sin IVA, Black Friday y diciembre, el equipo que procesa devoluciones a mano se vuelve el cuello de botella.'),
            ('Reclamos, clientes esperando su dinero y precios o stock desactualizados en fechas clave.',
             'Quejas ante la SIC, clientes esperando su dinero y precios o stock desactualizados en fechas clave.'),
            (P('Devoluciones y reembolsos verificados contra el medio de pago.'), P('Devoluciones, derecho de retracto y reembolsos verificados contra el medio de pago.')),
            (P('Carga de precios y stock para eventos comerciales.'), P('Facturas electrónicas y notas crédito conciliadas con la DIAN y el ERP.')),
            (P('Reportes de venta listos en tienda a primera hora.'), P('Carga de precios y stock en tiendas y marketplaces para eventos comerciales.')),
            # Manufactura
            ('Cuando compras, planta y logística se cruzan información a mano, el error llega antes que el pedido.',
             'Cuando compras, planta y comercio exterior se cruzan información a mano, el error llega antes que el pedido.'),
            ('Órdenes duplicadas, inventario que no cuadra y despachos detenidos.',
             'Órdenes duplicadas, inventario que no cuadra y mercancía detenida en puerto.'),
            (P('Órdenes de compra y facturas de proveedores registradas en el ERP.'), P('Órdenes de compra y facturas electrónicas de proveedores registradas en el ERP.')),
            (P('Cruce de información con navieras, agentes y puertos.'), P('Documentos de importación cruzados con agencias de aduanas, navieras y puertos.')),
            ('<text x="438" y="44" class="t1">Logística</text><text x="438" y="62" class="t2">Despacho</text>',
             '<text x="438" y="44" class="t1">Aduana</text><text x="438" y="62" class="t2">Importación</text>'),
            # Construcción
            (P('Conciliación de facturas y estados de cuenta con proveedores y subcontratistas.'),
             P('Conciliación de facturas electrónicas, retenciones y estados de cuenta con proveedores y subcontratistas.')),
            (P('Consolidación de reportes de avance y costos de obra entre hojas de cálculo, portales y ERP.'),
             P('Consolidación de reportes de avance y costos de obra entre Excel, portales y ERP.')),
            (P('Actas de avance y cortes de pago a subcontratistas validados con soportes.'),
             P('Actas de avance, cortes de obra y retención en garantía de subcontratistas.')),
            # Calculadora: COP por defecto, también USD
            ('            <input type="radio" name="cur" id="cur-mxn" value="MXN"><label for="cur-mxn">MXN</label>\n', ''),
        ],
    },
    'ec': {
        'PAIS': 'Ecuador', 'ISO': 'EC', 'LANG': 'es-EC', 'OGL': 'es_EC',
        'TAX': 'RUC', 'TAXID': '1790012345001', 'SOC': 'S.A.', 'SOC2': 'Cía. Ltda.',
        'AMT_SHORT': 'USD 2.150', 'AMT': 'USD 2.150,00',
        'extra': [
            # CTA del hero: agenda una asesoría → sección con ID CSS "agendar"
            ('<a class="btn btn-primary magnetic" href="#diagnostico" data-ev="cta_hero_click" data-ev-cta="primario">Encuentra tus primeros 5 procesos para automatizar',
             '<a class="btn btn-primary magnetic" href="#agendar" data-ev="cta_hero_click" data-ev-cta="primario">Agenda una asesoría'),
            ('IAC la distribuye e implementa en Ecuador.', 'IAC la distribuye e implementa en Ecuador, con equipo en Quito.'),
            # Contexto ecuatoriano
            ('Copiar datos de un correo al ERP, descargar reportes de tres portales, revisar facturas una por una: trabajo necesario, repetitivo y propenso a errores, hecho por personas que podrían atender clientes, analizar o decidir.',
             'Copiar datos de un correo al ERP, descargar reportes del SRI y de tres bancos, revisar comprobantes electrónicos uno por uno: trabajo repetitivo y propenso a errores, hecho por personas que podrían atender clientes o decidir.'),
            ('<span class="r-d">Factura #4821 registrada en SAP</span>', '<span class="r-d">Comprobante electrónico #4821 registrado en SAP</span>'),
            ("['Factura #4822 registrada en SAP']", "['Retención #4822 emitida y registrada en SAP']"),
            ('<h2 class="kicker rv" id="k-ind">Automatización de procesos por industria</h2>',
             '<h2 class="kicker rv" id="k-ind">Automatización de procesos por industria en Ecuador</h2>'),
            # Telecomunicaciones
            ('Clientes esperando, ejecutivos saturados y reclamos que escalan.',
             'Reclamos que vencen los plazos de ARCOTEL, abonados esperando y ejecutivos saturados.'),
            (P('Activaciones y portabilidad entre sistemas.'), P('Portabilidad numérica y activaciones entre CRM, facturación y red.')),
            (P('Conciliación de pagos y reconexión de servicios.'), P('Conciliación de recaudos con bancos, cooperativas y puntos de pago, y reconexión de servicios.')),
            (P('Apoyo a ejecutivos de servicio: el robot reúne la información del cliente mientras atienden.'),
             P('Atención de reclamos dentro de los plazos de ARCOTEL, con la información del abonado reunida por el robot.')),
            # Seguros
            ('Una póliza o un siniestro no deberían esperar a que alguien tenga tiempo de digitarlos.',
             'Una póliza, un siniestro o un reembolso médico no deberían esperar a que alguien tenga tiempo de digitarlos.'),
            ('Renovaciones que se pierden, SLA incumplidos y clientes que no vuelven.',
             'Renovaciones que se pierden, reportes a la Superintendencia de Compañías fuera de tiempo y clientes que no vuelven.'),
            (P('Emisión, renovación y migración de pólizas.'), P('Emisión y renovación de pólizas de vehículos, vida y asistencia médica.')),
            (P('Recepción y validación de siniestros con documentos leídos por IA.'), P('Liquidación de siniestros y reembolsos médicos con soportes leídos por IA.')),
            (P('Intercambio de archivos con bancos, aliados y proveedores.'), P('Conciliación de primas y reportes regulatorios con bancos, brókers y aliados.')),
            # Retail
            ('En temporada alta, el equipo que procesa devoluciones a mano se convierte en el cuello de botella.',
             'En Black Friday, temporada escolar y diciembre, el equipo que procesa devoluciones a mano se vuelve el cuello de botella.'),
            ('Reclamos, clientes esperando su dinero y precios o stock desactualizados en fechas clave.',
             'Reclamos de consumidores, clientes esperando su dinero y precios o stock desactualizados en fechas clave.'),
            (P('Carga de precios y stock para eventos comerciales.'), P('Comprobantes electrónicos y notas de crédito conciliados con el SRI y el ERP.')),
            (P('Reportes de venta listos en tienda a primera hora.'), P('Carga de precios y stock en locales y tienda en línea para eventos comerciales.')),
            # Manufactura y agroindustria exportadora
            ('Cuando compras, planta y logística se cruzan información a mano, el error llega antes que el pedido.',
             'Cuando compras, planta y comercio exterior se cruzan información a mano, el error llega antes que el embarque.'),
            ('Órdenes duplicadas, inventario que no cuadra y despachos detenidos.',
             'Órdenes duplicadas, inventario que no cuadra y contenedores detenidos en puerto.'),
            (P('Órdenes de compra y facturas de proveedores registradas en el ERP.'), P('Órdenes de compra y comprobantes electrónicos de proveedores registrados en el ERP.')),
            (P('Cruce de información con navieras, agentes y puertos.'), P('Declaraciones aduaneras en ECUAPASS cruzadas con agentes de aduana y navieras.')),
            ('<text x="438" y="44" class="t1">Logística</text><text x="438" y="62" class="t2">Despacho</text>',
             '<text x="438" y="44" class="t1">Aduana</text><text x="438" y="62" class="t2">ECUAPASS</text>'),
            # Construcción
            (P('Cruce de órdenes de compra contra remisiones y entradas de almacén de materiales.'),
             P('Cruce de órdenes de compra contra guías de remisión y entradas de bodega de materiales.')),
            (P('Conciliación de facturas y estados de cuenta con proveedores y subcontratistas.'),
             P('Conciliación de comprobantes electrónicos, retenciones y estados de cuenta con proveedores y subcontratistas.')),
            (P('Consolidación de reportes de avance y costos de obra entre hojas de cálculo, portales y ERP.'),
             P('Consolidación de reportes de avance y costos de obra entre Excel, portales y ERP.')),
            (P('Actas de avance y cortes de pago a subcontratistas validados con soportes.'),
             P('Planillas de avance y pagos a subcontratistas validados con soportes y fiscalización.')),
            ('<text x="302" y="44" class="t1">Almacén</text>', '<text x="302" y="44" class="t1">Bodega</text>'),
            ('<span class="r-d">Entrada de almacén conciliada con el proveedor</span>', '<span class="r-d">Entrada de bodega conciliada con el proveedor</span>'),
            ('<span class="r-d">Remisión #3381 cruzada con OC #7781</span>', '<span class="r-d">Guía de remisión #3381 cruzada con OC #7781</span>'),
            # NIT con formato colombiano en el campo con error → RUC incompleto
            ('<span class="bad">900.123</span><span class="good">900.123.456-7</span>',
             '<span class="bad">1790012</span><span class="good">1790012345001</span>'),
            # Calculadora: Ecuador está dolarizado → solo USD
            ('''        <fieldset class="field" style="border:0;margin:0;padding:0">
          <legend class="lbl" style="padding:0">Moneda</legend>
          <div class="seg">
            <input type="radio" name="cur" id="cur-cop" value="COP" checked><label for="cur-cop">COP</label>
            <input type="radio" name="cur" id="cur-usd" value="USD"><label for="cur-usd">USD</label>
            <input type="radio" name="cur" id="cur-mxn" value="MXN"><label for="cur-mxn">MXN</label>
          </div>
        </fieldset>
''', ''),
            ('Costo hora promedio (<span id="c-cur-l">COP</span>)', 'Costo hora promedio (<span id="c-cur-l">USD</span>)'),
            ('<input type="number" id="c-cost" min="0" step="any" value="35000"', '<input type="number" id="c-cost" min="0" step="any" value="6"'),
            ('id="o-cost">$ 67.200.000<small>COP</small>', 'id="o-cost">US$ 11.520<small>USD</small>'),
            ("var WEEKS=48, DEF={COP:35000,USD:9,MXN:170}", "var WEEKS=48, DEF={COP:35000,USD:6,MXN:170}"),
            ("($('input[name=\"cur\"]:checked',f)||{}).value||'COP'", "($('input[name=\"cur\"]:checked',f)||{}).value||'USD'"),
        ],
    },
    'mx': {
        'PAIS': 'México', 'ISO': 'MX', 'LANG': 'es-MX', 'OGL': 'es_MX',
        'TAX': 'RFC', 'TAXID': 'ACM010101AB1', 'SOC': 'S.A. de C.V.', 'SOC2': 'S. de R.L.',
        'AMT_SHORT': '$ 38,500 MXN', 'AMT': '$ 38,500.00',
        'extra': [
            # Título del hero con el verbo mexicano "capturar"
            ('<h1 id="t-hero" class="rv">Tu equipo no fue contratado para copiar y pegar. <span class="hl">Pero lo hace todos los días.</span></h1>',
             '<h1 id="t-hero" class="rv">Tu equipo no fue contratado para capturar datos. <span class="hl">Pero se le va el día en eso.</span></h1>'),
            ('Tu equipo no fue contratado para copiar y pegar. IAC pone', 'Tu equipo no fue contratado para capturar datos. IAC pone'),
            # CTA del hero: agenda una asesoría → sección con ID CSS "agendar"
            ('<a class="btn btn-primary magnetic" href="#diagnostico" data-ev="cta_hero_click" data-ev-cta="primario">Encuentra tus primeros 5 procesos para automatizar',
             '<a class="btn btn-primary magnetic" href="#agendar" data-ev="cta_hero_click" data-ev-cta="primario">Agenda una asesoría'),
            # Contexto mexicano
            ('Copiar datos de un correo al ERP, descargar reportes de tres portales, revisar facturas una por una: trabajo necesario, repetitivo y propenso a errores, hecho por personas que podrían atender clientes, analizar o decidir.',
             'Capturar datos de un correo en el ERP, descargar CFDI del SAT, revisar complementos de pago uno por uno: trabajo repetitivo y propenso a errores, hecho por personas que podrían atender clientes o decidir.'),
            ('<h2 class="kicker rv" id="k-ind">Automatización de procesos por industria</h2>',
             '<h2 class="kicker rv" id="k-ind">Automatización de procesos por industria en México</h2>'),
            ("['Siniestro #2093 radicado con documentos leídos por IA']", "['Complemento de pago #2093 conciliado con el banco']"),
            # Telecomunicaciones
            ('Cada activación, portabilidad o reclamo pasa por cinco pantallas antes de resolverse.',
             'Cada portabilidad, activación o queja pasa por cinco pantallas antes de resolverse.'),
            ('Clientes esperando, ejecutivos saturados y reclamos que escalan.',
             'Usuarios esperando, quejas que escalan a Profeco y ejecutivos saturados.'),
            (P('Activaciones y portabilidad entre sistemas.'), P('Portabilidad numérica y activaciones entre CRM, facturación y red.')),
            (P('Conciliación de pagos y reconexión de servicios.'), P('Conciliación de pagos en bancos y tiendas de conveniencia, y reconexión de servicios.')),
            (P('Apoyo a ejecutivos de servicio: el robot reúne la información del cliente mientras atienden.'),
             P('Atención de quejas con la información del usuario reunida por el robot mientras el ejecutivo atiende.')),
            # Seguros
            ('Una póliza o un siniestro no deberían esperar a que alguien tenga tiempo de digitarlos.',
             'Una póliza, un siniestro o un reembolso de gastos médicos no deberían esperar a que alguien tenga tiempo de capturarlos.'),
            ('Renovaciones que se pierden, SLA incumplidos y clientes que no vuelven.',
             'Renovaciones que se pierden, reportes a la CNSF fuera de tiempo y asegurados que no vuelven.'),
            (P('Emisión, renovación y migración de pólizas.'), P('Emisión y renovación de pólizas de autos, vida y gastos médicos mayores.')),
            (P('Recepción y validación de siniestros con documentos leídos por IA.'), P('Dictamen de siniestros y reembolsos con soportes y CFDI leídos por IA.')),
            (P('Intercambio de archivos con bancos, aliados y proveedores.'), P('Conciliación de primas y reportes regulatorios con bancos, agentes y promotorías.')),
            # Retail
            ('En temporada alta, el equipo que procesa devoluciones a mano se convierte en el cuello de botella.',
             'En el Buen Fin, Hot Sale y diciembre, el equipo que procesa devoluciones a mano se vuelve el cuello de botella.'),
            ('Reclamos, clientes esperando su dinero y precios o stock desactualizados en fechas clave.',
             'Quejas ante Profeco, clientes esperando su dinero y precios o stock desactualizados en fechas clave.'),
            (P('Carga de precios y stock para eventos comerciales.'), P('CFDI de ingreso y de egreso conciliados con el SAT y el ERP.')),
            (P('Reportes de venta listos en tienda a primera hora.'), P('Carga de precios y stock en tiendas y marketplaces para eventos comerciales.')),
            # Manufactura y comercio exterior
            ('Cuando compras, planta y logística se cruzan información a mano, el error llega antes que el pedido.',
             'Cuando compras, planta y comercio exterior se cruzan información a mano, el error llega antes que el embarque.'),
            ('Órdenes duplicadas, inventario que no cuadra y despachos detenidos.',
             'Órdenes duplicadas, inventario que no cuadra y mercancía detenida en la aduana.'),
            (P('Órdenes de compra y facturas de proveedores registradas en el ERP.'), P('Órdenes de compra y CFDI de proveedores registrados en el ERP.')),
            (P('Cruce de información con navieras, agentes y puertos.'), P('Pedimentos cruzados con agentes aduanales, VUCEM y operaciones IMMEX.')),
            (P('Reportes de producción e inventario consolidados cada día.'), P('Carta Porte y reportes de producción e inventario consolidados cada día.')),
            ('<text x="438" y="44" class="t1">Logística</text><text x="438" y="62" class="t2">Despacho</text>',
             '<text x="438" y="44" class="t1">Aduana</text><text x="438" y="62" class="t2">Pedimento</text>'),
            ('<span class="r-d">Booking cruzado con la naviera</span>', '<span class="r-d">Pedimento cruzado con el agente aduanal</span>'),
            # Construcción
            (P('Conciliación de facturas y estados de cuenta con proveedores y subcontratistas.'),
             P('Conciliación de CFDI, complementos de pago y estados de cuenta con proveedores y subcontratistas.')),
            (P('Consolidación de reportes de avance y costos de obra entre hojas de cálculo, portales y ERP.'),
             P('Consolidación de reportes de avance y costos de obra entre Excel, portales y ERP.')),
            (P('Actas de avance y cortes de pago a subcontratistas validados con soportes.'),
             P('Estimaciones de obra y pagos a subcontratistas validados con soportes y registro REPSE.')),
            # Vocabulario: "capturar" en lugar de "digitar"
            ('mal digitado', 'mal capturado'),
            ('Digitando en el ERP', 'Capturando en el ERP'),
            ('sin digitarlos', 'sin capturarlos'),
            ('<span class="bad">900.123</span><span class="good">900.123.456-7</span>',
             '<span class="bad">ACM0101</span><span class="good">ACM010101AB1</span>'),
            # En México la factura es un CFDI
            ('<b>Factura #4821</b>', '<b>CFDI #4821</b>'),
            ('<b>Factura #4820</b>', '<b>CFDI #4820</b>'),
            ('<span class="dh">factura.pdf</span>', '<span class="dh">cfdi.pdf</span>'),
            ('Leyendo factura.pdf…', 'Leyendo cfdi.pdf…'),
            ('<span class="r-d">Factura #4821 registrada en SAP</span>', '<span class="r-d">CFDI #4821 validado y registrado en SAP</span>'),
            ("['Factura #4822 registrada en SAP']", "['CFDI #4822 validado y registrado en SAP']"),
            ("'Factura #4907 con RFC inválido, derivada a una persona'", "'CFDI #4907 con RFC inválido, derivado a una persona'"),
            # Calculadora: MXN por defecto, también USD
            ('            <input type="radio" name="cur" id="cur-cop" value="COP" checked><label for="cur-cop">COP</label>\n', ''),
            ('<input type="radio" name="cur" id="cur-mxn" value="MXN"><label for="cur-mxn">MXN</label>',
             '<input type="radio" name="cur" id="cur-mxn" value="MXN" checked><label for="cur-mxn">MXN</label>'),
            ('<input type="radio" name="cur" id="cur-usd" value="USD"><label for="cur-usd">USD</label>\n            <input type="radio" name="cur" id="cur-mxn" value="MXN" checked><label for="cur-mxn">MXN</label>',
             '<input type="radio" name="cur" id="cur-mxn" value="MXN" checked><label for="cur-mxn">MXN</label>\n            <input type="radio" name="cur" id="cur-usd" value="USD"><label for="cur-usd">USD</label>'),
            ('Costo hora promedio (<span id="c-cur-l">COP</span>)', 'Costo hora promedio (<span id="c-cur-l">MXN</span>)'),
            ('<input type="number" id="c-cost" min="0" step="any" value="35000"', '<input type="number" id="c-cost" min="0" step="any" value="170"'),
            ('id="o-hours">1.920<small>h</small>', 'id="o-hours">1,920<small>h</small>'),
            ('id="o-cost">$ 67.200.000<small>COP</small>', 'id="o-cost">$ 326,400<small>MXN</small>'),
            ("($('input[name=\"cur\"]:checked',f)||{}).value||'COP'", "($('input[name=\"cur\"]:checked',f)||{}).value||'MXN'"),
            # Cifras escritas en el HTML con separador de miles mexicano
            ('<span class="ops-count" data-count="1284">1.284</span>', '<span class="ops-count" data-count="1284">1,284</span>'),
            ('Contador ilustrativo: 1.284 horas', 'Contador ilustrativo: 1,284 horas'),
            ('<div class="kp"><span>Horas devueltas</span><b>1.284</b></div>', '<div class="kp"><span>Horas devueltas</span><b>1,284</b></div>'),
            ('class="t3">1.248</text>', 'class="t3">1,248</text>'),
            ('class="t3">8.540</text>', 'class="t3">8,540</text>'),
        ],
    },
}


def build(code, cfg):
    s = BASE
    for a, b in COMMON + cfg['extra']:
        b = b.replace('{PAIS}', cfg['PAIS']).replace('{ISO}', cfg['ISO']).replace('{LANG}', cfg['LANG']) \
             .replace('{OGL}', cfg['OGL']).replace('{TAXID}', cfg['TAXID']).replace('{TAX}', cfg['TAX']) \
             .replace('{SOC2}', cfg['SOC2']).replace('{SOC}', cfg['SOC']).replace('{AMT_SHORT}', cfg['AMT_SHORT']) \
             .replace('{AMT}', cfg['AMT'])
        a = a.replace('{TAX}', cfg['TAX'])
        n = s.count(a)
        if n == 0:
            sys.exit(f'[{code}] no se encontró: {a[:90]!r}')
        s = s.replace(a, b)
    s = s.replace('<!-- [CONFIRMAR] URL definitiva de publicación -->',
                  f'<!-- [CONFIRMAR] URL definitiva de publicación para {cfg["PAIS"]} -->')
    out = os.path.join(HERE, f'index-{code}.html')
    open(out, 'w', encoding='utf-8').write(s)
    subprocess.run([sys.executable, os.path.join(HERE, 'build-elementor.py'), out,
                    os.path.join(HERE, f'elementor-rocketbot-{code}.html')], check=True)
    print('OK', out)


for code, cfg in COUNTRIES.items():
    build(code, cfg)
