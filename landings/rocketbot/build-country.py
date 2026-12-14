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

COUNTRIES = {
    'ec': {
        'PAIS': 'Ecuador', 'ISO': 'EC', 'LANG': 'es-EC', 'OGL': 'es_EC',
        'TAX': 'RUC', 'TAXID': '1790012345001', 'SOC': 'S.A.', 'SOC2': 'Cía. Ltda.',
        'AMT_SHORT': 'USD 2.150', 'AMT': 'USD 2.150,00',
        'extra': [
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
