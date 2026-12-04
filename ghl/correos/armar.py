# Viste los correos del low ticket con la plantilla (marca v3). El texto y los links salen
# del correo anterior (commit BASE), sin reescribir nada; el script lo comprueba.
# Uso: python -X utf8 ghl/correos/armar.py
import html, json, os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
BASE = '405bd24'  # última versión con el diseño anterior
# direcciones en la biblioteca de medios de GHL (las anota subir-imagenes.py)
IMGS = json.load(open(os.path.join(AQUI, 'imagenes-ghl.json'), encoding='utf-8'))

PAPEL, TINTA, CREMA = '#F4EEE3', '#2B2724', '#F1EBE0'
# libro: (color de tokens.json, texto sobre el color)
LAGO, MONTANA, RIO = ('#2B4E68', CREMA), ('#904932', CREMA), ('#46979E', TINTA)
HEROE, LIBERTADES = ('#B56851', CREMA), ('#8A5049', CREMA)
LETRA = "font-family:Manrope,-apple-system,'Segoe UI',Roboto,Arial,sans-serif"

NOMBRES = {'sanadores': 'Sanadores Libres', 'lago': 'Lo que el lago te enseña',
           'montana': 'Lo que la montaña te enseña', 'viento': 'Lo que el viento te enseña',
           'rio': 'Lo que el río te enseña', 'bosque': 'Lo que el bosque te enseña',
           'heroe': 'Héroe descapado', 'libertades': 'Las 7 libertades fundamentales'}

# correo: (color, cabecera, tapa junto al link del capítulo)
CORREOS = {
    'obra-entrega': (LAGO, 'obra', None),
    'h-phr': (LAGO, 'medallon:rana', 'lago'),
    'h-guiadeprecios': (LAGO, 'medallon:rana', 'lago'),
    'h-impostor': (LAGO, 'medallon:rana', 'lago'),
    'h-generador-caja': (MONTANA, 'medallon:montana', 'montana'),
    'h-creatuprotocolo': (MONTANA, 'medallon:montana', 'montana'),
    'h-automatizar': (RIO, 'medallon:rio', 'rio'),
    'h-recursos': (LAGO, 'medallon:fogon', None),
    'e-clinica-del-lider': (HEROE, 'tapa:heroe', None),
    'e-materias-pendientes': (LIBERTADES, 'tapa:libertades', None),
    'e-intangibles': (LIBERTADES, 'tapa:libertades', None),
    'e-mastermind': (LAGO, 'medallon:cumbre', None),
    'e-heroe-descapado': (HEROE, 'tapa:heroe', None),
}


def asuntos():
    j = json.load(open(os.path.join(AQUI, 'asuntos-herramientas-y-espera.json'), encoding='utf-8'))
    a = {'obra-entrega': 'Tus 8 libros'}  # asunto del flujo «Tu nuevo precio · entrega» (README)
    a.update({'h-' + k: v[0] for k, v in j['herramientas'].items()})
    a.update({'e-' + k: v[0] for k, v in j['espera'].items()})
    return a


# Cambios de texto decididos por Javo después de BASE: (texto viejo, texto nuevo)
CAMBIOS = {
    # 4 dic 2026: sin el vivo de los jueves, como dice el correo que hoy está en GHL
    'h-recursos': [('las seis herramientas, el aula y el vivo de los jueves a las 19:00 (hora de Argentina), '
                    'donde traes tu caso y te vas con un plan.',
                    'las seis herramientas y mis avisos, en un solo lugar.')],
}


def anterior(nombre):
    s = subprocess.run(['git', '-C', RAIZ, 'show', '%s:ghl/correos/html/%s.html' % (BASE, nombre)],
                       capture_output=True, check=True).stdout.decode('utf-8')
    for viejo, nuevo in CAMBIOS.get(nombre, []):
        assert s.count(viejo) == 1, nombre + ': no encuentro el texto a cambiar'
        s = s.replace(viejo, nuevo)
    return s


def contraste(a, b):
    def lum(c):
        v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
        return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + .05) / (y + .05)


def img(archivo, ancho, alt, extra=''):
    return ('<img src="%s" width="%d" alt="%s" border="0" style="display:block;width:%dpx;max-width:100%%;'
            'height:auto;border:0;%s">' % (IMGS[archivo]['url'], ancho, html.escape(alt), ancho, extra))


def cabecera(que):
    if que == 'obra':  # las 8 tapas, en dos filas de cuatro
        filas = ''
        for fila in (list(NOMBRES)[:4], list(NOMBRES)[4:]):
            filas += '<tr>' + ''.join(
                '<td width="25%%" align="center" valign="top" style="padding:4px">%s</td>'
                % img('tapa-%s.jpg' % k, 118, NOMBRES[k], 'width:100%;') for k in fila) + '</tr>'
        return ('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0" '
                'style="max-width:520px">%s</table>' % filas)
    tipo, k = que.split(':')
    if tipo == 'tapa':
        return img('tapa-%s.jpg' % k, 180, NOMBRES[k], 'margin:0 auto;')
    return img('medallon-%s.png' % k, 168, '', 'margin:0 auto;')


def sin_viuda(s):
    # ninguna palabra sola al final: las dos últimas van juntas (fuera de las etiquetas)
    return re.sub(r' (?=[^ <>]+(?:</[ai]>[^ <>]*)?$)', '&nbsp;', s)


def parrafo(dentro, margen=18):
    dentro = sin_viuda(dentro)
    # número con su unidad en la misma línea
    dentro = re.sub(r'(\d) (minutos|USD|horas|semanas|libros)\b', r'\1&nbsp;\2', dentro)
    return '<p class="texto" style="margin:0 0 %dpx;%s;font-weight:500;font-size:17px;line-height:1.65;color:%s">%s</p>' % (
        margen, LETRA, TINTA, dentro)


def enlaces(dentro, color):
    c = color if contraste(color, PAPEL) >= 4.5 else TINTA
    return re.sub(r'<a href="([^"]*)" style="[^"]*">',
                  lambda m: '<a class="enlace" href="%s" style="color:%s;font-weight:700;text-decoration:underline">'
                  % (m[1], c), dentro)


def boton(href, texto, color):
    fondo, letra = color
    return ('<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:0 auto">'
            '<tr><td class="boton" align="center" bgcolor="%s" style="background-color:%s;border:1px solid %s;'
            'border-radius:8px;mso-padding-alt:16px 26px">'
            '<a href="%s" style="display:inline-block;padding:16px 26px;%s;font-weight:700;font-size:19px;'
            'line-height:1.3;color:%s;text-decoration:none;mso-padding-alt:0">%s</a></td></tr></table>'
            % (fondo, fondo, fondo, href, LETRA, letra, texto))


def cuerpo(parrafos, color, tapa):
    out, hay_boton = [], False
    for p in parrafos:
        m = re.match(r'<a href="([^"]*)" style="[^"]*">(→.*?)</a>(.*)$', p)
        if m and not hay_boton:
            hay_boton = True
            resto = m[3].strip()
            out.append('<div style="padding:8px 0 %dpx">%s</div>' % (8 if resto else 26, boton(m[1], m[2], color)))
            if resto:
                out.append(parrafo(resto, 26).replace('margin:0 0', 'text-align:center;margin:0 0'))
        elif m and tapa:
            out.append('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0" '
                       'style="margin:4px 0 22px"><tr><td width="88" valign="middle">%s</td>'
                       '<td valign="middle" style="padding-left:16px">%s</td></tr></table>'
                       % (img('tapa-%s.jpg' % tapa, 88, NOMBRES[tapa]), parrafo(enlaces(p, color[0]), 0)))
        else:
            out.append(parrafo(enlaces(p, color[0])))
    return '\n'.join(out)


def texto_plano(s):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', s)).split())


def main():
    plantilla = open(os.path.join(AQUI, 'plantilla-correo.html'), encoding='utf-8').read()
    asunto, fallas = asuntos(), []
    for nombre, (color, que, tapa) in CORREOS.items():
        viejo = anterior(nombre)
        parrafos = [p for p in re.findall(r'<p>(.*?)</p>', viejo, re.S) if p != '<br>']
        titulo = color[0] if contraste(color[0], PAPEL) >= 2.9 else TINTA
        nuevo_cuerpo = cuerpo(parrafos, color, tapa)
        nuevo = (plantilla.replace('<title>%%ASUNTO%%', '<title>' + html.escape(asunto[nombre], quote=False))
                 .replace('%%ASUNTO%%', sin_viuda(re.sub(r'(\d) ', r'\1&nbsp;', html.escape(asunto[nombre], quote=False))))
                 .replace('%%COLOR_TITULO%%', titulo)
                 .replace('%%CABECERA%%', cabecera(que))
                 .replace('%%CUERPO%%', nuevo_cuerpo))
        open(os.path.join(AQUI, 'html', nombre + '.html'), 'w', encoding='utf-8', newline='\n').write(nuevo)
        # Comprobaciones: mismo texto, mismos links, mismos campos
        if texto_plano(nuevo_cuerpo) != texto_plano(' '.join(parrafos)):
            fallas.append(nombre + ': texto distinto')
        links = lambda s: re.findall(r'<a [^>]*href="([^"]*)"', s)
        if links(viejo) != links(nuevo_cuerpo):
            fallas.append(nombre + ': links distintos')
        campos = lambda s: sorted(re.findall(r'\{\{.*?\}\}', s))
        if campos(viejo) != campos(nuevo):
            fallas.append(nombre + ': campos distintos')
    print('%d correos armados.' % len(CORREOS), 'Texto, links y campos iguales.' if not fallas else fallas)
    sys.exit(1 if fallas else 0)


main()
