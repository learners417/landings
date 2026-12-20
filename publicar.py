"""Arma site/: lo que Vercel publica. Cada página queda con el nombre de su ruta en GHL
(tuclinica.digital/phr → site/phr.html), y Vercel la sirve en /phr."""
import pathlib, shutil
ECO = pathlib.Path(__file__).resolve().parent
DIST, FIJAS, SITE = ECO / 'dist', ECO / 'fijas', ECO / 'site'
RUTA = {'agenda.html': 'instala-tu-clinica', 'preparacion.html': 'preparacion',
        'recursos.html': 'recursos-gratuitos', 'gracias.html': 'gracias'}
TAMBIEN = {'recursos.html': ['para-empezar']}   # /para-empezar (nombre del Mapa, 8 nov 2026); /recursos-gratuitos sigue andando
FUERA = {'piel-generador.html'}          # la capa del generador se pega aparte, no es una página
# la piel v19 en el resto del ecosistema (19 dic 2026, TCD: «sí»): centros, agenda, llamada y regalos. Las propuestas de clientes, no; /clase y /gracias-clase eran de la clase del 10 dic, ya pasada.
V19ECO = {'centros.html', 'centros-longevidad.html', 'centros-preparacion.html', 'chequeo.html',
          'agenda.html', 'preparacion.html', 'diagnostico.html', 'preparar-regalo-centros.html', 'preparar-regalo-profesionales.html'}
V19ECO_CSS, V19ECO_JS = (ECO / 'src/v19eco.css').read_text(), (ECO / 'src/v19eco.js').read_text()
def v19eco(s):
    import re
    s = s.replace('<html lang="es"', '<html lang="es" translate="no"', 1)
    s = s.replace('</head>', '<meta name="google" content="notranslate">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600..900&display=swap">\n<style>\n' + V19ECO_CSS + '\n</style>\n</head>', 1)
    i = s.index('</head>'); m = re.compile(r'<body[^>]*>').search(s, i); b = m.group(0)
    b2 = b.replace('class="', 'class="v19e ', 1) if 'class="' in b else b.replace('<body', '<body class="v19e"', 1)
    s = s[:m.start()] + b2 + s[m.end():]
    if 'clarity' not in s.lower():   # 20 dic 2026: medir también centros y regalos (dónde abandonan)
        cid = re.search(r"clarity:\s*'([^']+)'", (ECO / 'src/config.js').read_text()).group(1)
        s = s.replace('</head>', '<script>window.TCD=window.TCD||{};window.TCD.clarity=window.TCD.clarity||%r;</script>\n<script>\n' % cid + (ECO / 'src/clarity.js').read_text() + '\n</script>\n</head>', 1)
    return s[:s.rindex('</body>')] + '<script>\n' + V19ECO_JS + '\n</script>\n' + s[s.rindex('</body>'):]
if SITE.exists(): shutil.rmtree(SITE)
SITE.mkdir()
n = 0
# dist/: lo que arma build.py desde pages/ · fijas/: la agenda y la preparación (se editan directo)
fijas = {f.name for f in FIJAS.glob('*.html')}
for f in sorted(list(DIST.glob('*.html')) + list(FIJAS.glob('*.html'))):
    if f.name in FUERA or (f.parent == DIST and f.name in fijas): continue
    ruta = RUTA.get(f.name) or (('libro/' + f.stem[6:]) if f.stem.startswith('libro-') else f.stem)   # libro-lago → /libro/lago
    (SITE / f'{ruta}.html').parent.mkdir(parents=True, exist_ok=True)
    if f.name in V19ECO: (SITE / f'{ruta}.html').write_text(v19eco(f.read_text()))
    else: shutil.copy(f, SITE / f'{ruta}.html')
    n += 1
    for otra in TAMBIEN.get(f.name, []):           # la misma página con otra ruta de GHL
        shutil.copy(SITE / f'{ruta}.html', SITE / f'{otra}.html'); n += 1
(SITE / 'index.html').write_text('<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><meta name="robots" content="noindex">'
    '<meta http-equiv="refresh" content="0;url=https://tuclinica.digital/inicio"><title>Javo Katz</title></head><body></body></html>\n')
print(n, 'páginas en site/')
import marca4   # 20 dic 2026: letra del manual v4 (Cal Sans + Inter SemiBold) en todo menos las privadas
print(marca4.aplicar(SITE), 'páginas con la letra del manual v4')
