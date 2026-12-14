"""Genera elementor-rocketbot.html a partir de index.html.

El resultado se pega en un widget HTML de Elementor. Todo el CSS queda
limitado al contenedor #iac-rb, las animaciones llevan el prefijo irb- y el
JavaScript solo busca elementos dentro de ese contenedor, para no chocar con
el tema de WordPress.

Uso:  python3 build-elementor.py [origen.html] [salida.html]
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
import sys
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'index.html')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'elementor-rocketbot.html')
ROOT = '#iac-rb'

src = open(SRC, encoding='utf-8').read()

css = src[src.index('<style>') + 7:src.index('</style>')]
jsonld = src[src.index('<script type="application/ld+json">'):]
jsonld = jsonld[:jsonld.index('</script>') + 9]
body = src[src.index('<body>') + 6:src.index('</body>')]
script_i = body.rindex('<script>')
markup, js = body[:script_i], body[script_i:]

# ---------- CSS ----------
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
names = re.findall(r'@keyframes\s+([\w-]+)', css)
for n in sorted(set(names), key=len, reverse=True):
    css = re.sub(r'@keyframes\s+' + n + r'\b', '@keyframes irb-' + n, css)

def rename_anim(m):
    val = m.group(2)
    for n in set(names):
        val = re.sub(r'(?<![\w-])' + re.escape(n) + r'(?![\w-])', 'irb-' + n, val)
    return m.group(1) + val
css = re.sub(r'(animation(?:-name)?\s*:)([^;}]*)', rename_anim, css)

def scope_sel(sel):
    sel = sel.strip()
    if not sel:
        return sel
    if sel in (':root', 'html', 'body'):
        return ROOT
    for pre, rep in (('html:not(.js)', ROOT + ':not(.js)'), ('.js ', ROOT + '.js '), ('.show-tbc ', ROOT + '.show-tbc ')):
        if sel.startswith(pre):
            return rep + sel[len(pre):] if pre.endswith(' ') else rep + sel[len(pre):]
    return ROOT + ' ' + sel

def split_top(text):
    """Divide en bloques de nivel superior: (prelude, cuerpo)."""
    out, i, n = [], 0, len(text)
    while i < n:
        j = text.find('{', i)
        if j == -1:
            break
        prelude = text[i:j].strip()
        depth, k = 1, j + 1
        while depth and k < n:
            if text[k] == '{':
                depth += 1
            elif text[k] == '}':
                depth -= 1
            k += 1
        out.append((prelude, text[j + 1:k - 1]))
        i = k
    return out

def scope(text, in_container=False):
    res = []
    for pre, inner in split_top(text):
        if pre.startswith('@keyframes'):
            res.append(pre + '{' + inner + '}')
        elif pre.startswith('@media') and 'width' in pre:
            # El diseño responde al ancho real del widget, no al de la pantalla
            cond = pre[len('@media'):].strip()
            res.append('@container irb ' + cond + '{' + scope(inner, True) + '}')
        elif pre.startswith('@media') or pre.startswith('@supports'):
            res.append(pre + '{' + scope(inner, in_container) + '}')
        else:
            sels = []
            for x in pre.split(','):
                sc = scope_sel(x)
                if in_container and sc == ROOT:
                    sc = ROOT + ' .iac-main > *'   # un contenedor no puede estilarse a sí mismo
                sels.append(sc)
            res.append(', '.join(sels) + '{' + inner.strip() + '}')
    return '\n'.join(res)

reset = f"""{ROOT}, {ROOT} *, {ROOT} *::before, {ROOT} *::after{{ box-sizing:border-box; }}
{ROOT} h1, {ROOT} h2, {ROOT} h3, {ROOT} h4, {ROOT} p, {ROOT} li, {ROOT} a, {ROOT} span, {ROOT} label, {ROOT} summary{{ font-family:inherit; text-transform:none; }}
{ROOT} h1, {ROOT} h2, {ROOT} h3, {ROOT} h4{{ color:inherit; letter-spacing:normal; font-style:normal; }}
{ROOT} ul, {ROOT} ol{{ margin:0; padding:0; }}
{ROOT} li{{ margin:0; }}
{ROOT} button{{ background:none; border:0; padding:0; margin:0; box-shadow:none; text-transform:none; letter-spacing:inherit; line-height:inherit; border-radius:0; min-height:0; width:auto; }}
{ROOT} a:hover, {ROOT} a:focus{{ text-decoration:inherit; }}
{ROOT} input, {ROOT} select, {ROOT} textarea{{ margin:0; box-shadow:none; font-family:inherit; text-transform:none; letter-spacing:normal; line-height:normal; }}
{ROOT} input[type=range]{{ border:0; padding:0; border-radius:0; background:transparent; box-shadow:none; }}
{ROOT} input[type=radio]{{ margin:0; }}
{ROOT}{{ position:relative; width:100%; text-align:left; isolation:isolate; }}
{ROOT} .iac-main{{ container-type:inline-size; container-name:irb; }}"""

css_out = reset + '\n' + scope(css)
# Unidades relativas a la pantalla → relativas al contenedor
css_out = re.sub(r'(\d)vw\b', r'\1cqi', css_out)

# ---------- HTML ----------
markup = markup.replace('<main id="main">', '<div class="iac-main">').replace('</main>', '</div>')
markup = re.sub(r'\n{3,}', '\n\n', markup).strip()

# ---------- JS ----------
js = js.replace("var d=document, root=d.documentElement, w=window;",
                "var d=document, root=d.documentElement, w=window, RB=d.getElementById('iac-rb');\n  if(!RB || RB.getAttribute('data-init')) return; RB.setAttribute('data-init','1');")
js = js.replace("function $(s,c){return (c||d).querySelector(s)}", "function $(s,c){return (c||RB).querySelector(s)}")
js = js.replace("function $$(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))}", "function $$(s,c){return Array.prototype.slice.call((c||RB).querySelectorAll(s))}")
js = js.replace("root.classList.add('show-tbc')", "RB.classList.add('show-tbc')")
assert "RB.classList.add('show-tbc')" in js and "(c||RB).querySelector" in js

# ---------- Prefijo irb- en todas las clases ----------
# Los temas de WordPress usan clases genéricas (.row, .tab, .btn, .progress...)
# que se colarían en la landing. Se renombran en CSS, HTML y JS.
KEEP = {'js', 'show-tbc', 'iac-rb'}
CLS = set(re.findall(r'(?<![0-9])\.([A-Za-z_][\w-]*)', re.sub(r'url\([^)]*\)', '', css)))
for attr in re.findall(r'class="([^"]*)"', markup):
    CLS.update(attr.split())
CLS -= KEEP
P = 'irb-'

def map_tokens(txt):
    return ' '.join(P + t if t in CLS else t for t in txt.split(' '))

def map_selectors(txt):
    return re.sub(r'(?<![0-9])\.([A-Za-z_][\w-]*)', lambda m: '.' + P + m.group(1) if m.group(1) in CLS else m.group(0), txt)

# CSS (sin tocar url(...) con SVG embebido)
parts = re.split(r'(url\([^)]*\))', css_out)
css_out = ''.join(x if x.startswith('url(') else map_selectors(x) for x in parts)
# HTML
markup = re.sub(r'class="([^"]*)"', lambda m: 'class="' + map_tokens(m.group(1)) + '"', markup)

# JS: solo dentro de cadenas de texto
def fix_literal(m):
    q, body_ = m.group(1), m.group(2)
    body_ = re.sub(r'class="([^"]*)"', lambda k: 'class="' + map_tokens(k.group(1)) + '"', body_)
    if re.fullmatch(r'[A-Za-z_][\w-]*( [A-Za-z_][\w-]*)*', body_) and all(t in CLS for t in body_.split(' ')):
        body_ = map_tokens(body_)
    elif '.' in body_:
        body_ = map_selectors(body_)
    return q + body_ + q
js = re.sub(r"(')((?:[^'\\\n]|\\.)*)'", fix_literal, js)

# Script robusto ante optimizadores (LiteSpeed, WP Rocket, Cloudflare):
# no se difiere ni se retrasa, y arranca cuando el DOM está listo.
NOOPT = 'data-no-optimize="1" data-no-defer="1" data-cfasync="false" nowprocket'
inner = js.strip()
assert inner.startswith('<script>') and inner.endswith('</script>')
inner = inner[len('<script>'):-len('</script>')].strip()
js = ('<script ' + NOOPT + '>\n(function(){\n  function boot(){\n' + inner +
      '\n  }\n  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",boot); else boot();\n})();\n</script>')

out = f"""<!-- ==========================================================
     Landing Rocketbot por IAC · Código para un widget HTML de Elementor
     Generado desde index.html con build-elementor.py. No editar a mano:
     cambia index.html y vuelve a generar este archivo.
     ========================================================== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap">
{jsonld}
<style>
{css_out}
</style>
<div id="iac-rb" class="iac-rb">
<script data-no-optimize="1" data-no-defer="1" data-cfasync="false" nowprocket>document.getElementById('iac-rb').classList.add('js');</script>
{markup}
</div>
{js.strip()}
"""
open(OUT, 'w', encoding='utf-8').write(out)
print('OK', OUT, len(out.encode('utf-8')) // 1024, 'KB')
