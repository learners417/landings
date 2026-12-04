"""Tarjetas para compartir (og:image, 1200 x 630) con el manual de marca v3 y la piel orgánica (dic 2026).
Papel con grano, un color de libro por tarjeta, hilo de oro, tapas finales (imgs/tapas4) enteras y el medallón
que build.py (ORG) nombra para la página. Las que ORG marca con «tcd:» titulan en Manrope; los libros, en Literata.

Dibuja con el Chrome sin ventana que ya esté en la máquina (el de Remotion o el instalado); las letras
vienen de Google Fonts, como en las páginas. No hay nada que instalar (OG_CHROME=ruta para elegir otro).
Armar:     python -X utf8 og/tarjeta.py                      (todas, en imgs/og/, menos las CONGELADAS)
           python -X utf8 og/tarjeta.py imgs/og libros phr   (solo esas)
Las que ya llevan una tapa van sin medallón: repetía el dibujo y sumaba un segundo aro (decidido por Javo, dic 2026).
Después: subir a main, purgar jsDelivr y, si la imagen es nueva, cargar su URL en el panel SEO de GHL
(Imágenes): https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/og/<clave>.jpg
"""
import sys, os, re, ast, html, glob, pathlib, tempfile, subprocess
from PIL import Image

AQUI = pathlib.Path(__file__).resolve().parent
REPO = AQUI.parent
LETRAS = ('https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800'
          '&family=Literata:ital,wght@0,600;1,400&display=block')

# la misma lista que usa el armado: qué medallón lleva cada página y cuál es de marca TCD
ORG = ast.literal_eval(re.search(r'^ORG=(\{.*?\})\s*$', (REPO / 'build.py').read_text(encoding='utf-8'), re.S | re.M).group(1))
# el grano de la piel orgánica, tal cual
GRANO = re.search(r'--grano:url\("([^"]+)"\)', (REPO / 'src/organico.css').read_text(encoding='utf-8')).group(1)
PAGINA_DE = {'para-empezar': 'recursos'}   # la tarjeta y la página tienen otro nombre
CONGELADAS = {'preparacion'}               # embudo de Instalación (campaña activa): solo si se pide por su nombre

# tokens.json del manual de marca v3
COL = {
    'sanadores': '#3F5450', 'lago': '#2B4E68', 'montana': '#904932', 'viento': '#B48B3F', 'rio': '#46979E',
    'bosque': '#294637', 'heroe': '#B56851', 'libertades': '#8A5049', 'noche': '#1C3345',
    'papel': '#F4EEE3', 'tinta': '#2B2724', 'crema': '#F1EBE0', 'oro': '#A8875A', 'oro_texto': '#7A5F33',
}
CON_TINTA = {'viento', 'rio'}              # colores claros: lo escrito encima va en tinta

def uri(p):
    return pathlib.Path(p).as_uri()

def img(rel):
    return uri(REPO / rel)

def telefono(dia):
    return f'<div class="tel"><img src="{img("imgs/app/" + dia + ".webp")}" alt=""></div>'

def tapa(k):
    return f'<img class="tapa" src="{img("imgs/tapas4/" + k + "-grande.webp")}" alt="">'

def estante(clase, *filas):
    return f'<div class="estante {clase}">' + ''.join('<div>' + ''.join(tapa(k) for k in f) + '</div>' for f in filas) + '</div>'

def una(k):
    return f'<div class="una">{tapa(k)}</div>'

def obra():
    return estante('ocho', ('sanadores', 'heroe', 'libertades'), ('lago', 'montana', 'viento'), ('rio', 'bosque'))

def sur():
    return estante('cinco', ('lago', 'montana', 'viento'), ('rio', 'bosque'))

def numeral(n, txt):
    return f'<div class="num"><b>{n}</b><span>{texto(txt)}</span></div>'

def cita(txt):
    return f'<div class="cita">{texto(txt)}</div>'

def medalla_grande():
    return 'MEDALLA'                       # el medallón de la página es el objeto de la tarjeta

def texto(s):
    s = html.escape(s)
    s = re.sub(r'(\d) (?=[a-záéíóú])', '\\1\u00a0', s)                  # el número no se separa de su unidad
    s = re.sub(r' (\S{1,9})$', '\u00a0\\1', s)                          # ninguna palabra corta sola al final
    return s

LIBRO = {'sanadores': 'Sanadores Libres', 'lago': 'Lo que el lago te enseña', 'montana': 'Lo que la montaña te enseña',
         'viento': 'Lo que el viento te enseña', 'rio': 'Lo que el río te enseña', 'bosque': 'Lo que el bosque te enseña',
         'heroe': 'Héroe descapado', 'libertades': 'Las 7 libertades fundamentales'}

T = {}
def t(clave, titulo, bajada, color, objeto, marca=None):
    T[clave] = dict(titulo=titulo, bajada=bajada, color=color, objeto=objeto, marca=marca)

t('inicio', 'Ganas bien.\nEl problema\nes lo que te\ncuesta ganarlo.', 'En 90 días, tu programa y el sistema que lo vende.', 'bosque', telefono('dia88'))
t('para-empezar', 'Empieza hoy, con tus números.', 'Seis herramientas con resultado en minutos.', 'lago', telefono('dia1'))
t('preparacion', 'Espera: te falta un paso.', 'Mira este video antes de tu diagnóstico.', 'montana', telefono('dia10'))
t('herramienta', 'Tus herramientas.', 'Tu precio, tus mensajes, tu protocolo y tu hora real.', 'lago', telefono('dia5'))
t('phr', 'Cuánto vale tu hora real.', 'Lo que te queda por cada hora que de verdad trabajas.', 'lago', telefono('dia5'))
t('generador-caja', 'Los consultantes que ya tienes valen más.', 'Los 5 mensajes para volver a hablarles esta semana.', 'viento', telefono('dia30'))
t('automatizar', 'Un consultorio\nque funciona\naunque tú pares.', 'Qué herramienta resuelve cada hora de gestión.', 'rio', telefono('dia38'))
t('creatuprotocolo', 'Vende el resultado.', 'Las 3 cosas que tiene un protocolo que se vende.', 'lago', telefono('dia4'))
t('guiadeprecios', 'Un precio sano es parte del cuidado.', 'Lo que sostiene tu precio y los 3 pasos para subirlo.', 'lago', telefono('dia5'))
t('impostor', 'Es un meme, y se cambia.', '«¿Quién soy yo para cobrar esto?» Los 3 patrones y tu primer movimiento.', 'lago', telefono('dia3'))
t('libros', 'Los 8 libros de Javo Katz', 'Y los primeros cinco días de mi app.', 'noche', obra())
t('capitulos', '¿Por cuál libro empiezas?', 'El primer capítulo de cada libro, para leer aquí mismo.', 'noche', obra())
for k in ('sanadores', 'lago', 'montana', 'viento', 'rio', 'bosque', 'libertades'):
    t('capitulo-' + k, LIBRO[k].replace(' te enseña', '\nte enseña').replace(' fundamentales', '\nfundamentales'), 'Lee el primer capítulo, aquí mismo.', k, una(k))
t('capitulo-heroe', 'Héroe descapado', 'Lee la apertura, aquí mismo.', 'heroe', una('heroe'))
t('lo-que-el-sur-te-ensena', 'Lo que el sur te enseña.', 'Cinco paisajes de la Patagonia. 33 lecciones en cada uno.', 'noche', sur())
t('heroe-descapado', 'Héroe descapado.', '84 días para salir del agotamiento sin parar tu negocio.', 'heroe', una('heroe'))
t('materias-pendientes', 'Materias pendientes.', 'Lo que la escuela no te enseñó a propósito.', 'montana', numeral('7', 'materias, un libro por materia'))
t('intangibles', 'Intangibles.', 'Los grandes maestros, llevados al día a día de quien emprende.', 'bosque', cita('Lo que no se toca pero te toca.'))
t('clinica-del-lider', 'Rinde más.\nVive mejor.', 'Una clínica digital para dueños y directores.', 'noche', numeral('12', 'semanas, con tu equipo detrás'), marca='Javo Katz')
t('camino', '90 días.\nDel lago al bosque.', 'Cinco estaciones. En cada una instalas un sistema.', 'lago', medalla_grande())
t('la-cima', '4 días en Bariloche.', 'Del 17 al 20 de diciembre. Las cinco estaciones, en persona.', 'noche', medalla_grande())
t('mastermind', 'A la mesa con los más comprometidos.', 'Una mesa chica, por invitación.', 'montana', medalla_grande())
t('prensa', 'Javo Katz.', 'Mentor, autor de ocho libros y fundador de Tu Clínica Digital.', 'noche', obra())
for clave, nombre, libro in (('libro-umbral', 'El umbral', 'sanadores'), ('libro-audio', 'Regrabar', 'sanadores'),
                             ('libro-lago', 'La orilla', 'lago'), ('libro-montana', 'La ruta', 'montana'),
                             ('libro-viento', 'Planear', 'viento'), ('libro-rio', 'El cauce', 'rio'),
                             ('libro-bosque', 'Los anillos', 'bosque')):
    t(clave, nombre, 'La meditación de\n' + LIBRO[libro] + '.', libro, una(libro))

def de_org(clave):
    """(es de marca TCD, medallón o '')"""
    v = ORG.get(PAGINA_DE.get(clave, clave))
    if v is None:                          # preparacion: no está en la piel, es de TCD
        return True, ''
    return (True, v[4:]) if v.startswith('tcd:') else (False, v)

CSS = """
*{box-sizing:border-box;margin:0}
html,body{width:1200px;height:630px;overflow:hidden;background:%(papel)s}
.c{position:relative;width:1200px;height:630px;display:flex;gap:52px;padding:40px 40px 40px 68px;background-image:var(--grano)}
.izq{flex:1;display:flex;flex-direction:column;min-width:0;padding-top:14px}
.marca{display:flex;align-items:center;gap:14px;font:800 30px/1 Manrope;color:%(tinta)s;letter-spacing:-.01em}
.lomos{display:inline-flex;gap:4px;height:34px}
.lomos i{width:8px;border-radius:3px}
.sello{width:118px;height:118px;border-radius:50%%;margin-top:26px}
.texto{margin-top:auto}
h1{font:800 72px/1.04 Manrope;letter-spacing:-.028em;color:%(tinta)s;text-wrap:balance}
.libro{font-variant-numeric:lining-nums}
.libro h1{font-family:Literata;font-weight:600;letter-spacing:-.022em;line-height:1.07}
p{margin-top:20px;font:600 30px/1.34 Manrope;color:%(tinta)s;opacity:.78;text-wrap:balance}
.hilo{position:relative;height:1px;background:%(oro)s;margin-top:30px}
.hilo i{position:absolute;left:118px;top:-4px;width:9px;height:9px;border-radius:50%%;background:%(papel)s;box-shadow:0 0 0 1px %(oro)s}
.firma{height:42px;padding-top:20px;font:600 19px/1 Literata;letter-spacing:.3em;color:%(oro_texto)s}
.panel{position:relative;flex:none;width:468px;height:550px;border-radius:28px;overflow:hidden;background:var(--c) var(--grano);color:var(--s)}
.tel{position:absolute;left:50%%;bottom:-120px;transform:translateX(-50%%);width:272px;padding:10px;border-radius:44px;background:%(tinta)s;box-shadow:0 18px 34px rgba(0,0,0,.26)}
.tel img{display:block;width:100%%;border-radius:34px}
.tapa{display:block;width:auto;border-radius:4px;box-shadow:0 0 0 1px rgba(241,235,224,.22),0 16px 30px rgba(0,0,0,.34)}
.una,.estante,.num,.cita,.grande{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.una .tapa{height:468px}
.estante div{display:flex;gap:16px}
.estante{gap:16px}
.ocho .tapa{height:158px}
.cinco .tapa{height:204px}
.num{text-align:center;padding:0 40px}
.num b{font:800 230px/.9 Manrope;letter-spacing:-.04em}
.libro .num b{font-family:Literata;font-weight:600}
.num span{margin-top:26px;padding-top:24px;border-top:1px solid %(oro)s;font:600 31px/1.3 Manrope;text-wrap:balance}
.cita{padding:0 46px;font:italic 400 54px/1.22 Literata;text-align:center;text-wrap:balance}
.grande img{width:404px;height:404px;border-radius:50%%;box-shadow:0 16px 30px rgba(0,0,0,.26)}
"""

# achica el título hasta que respire y deja anotado en el body lo que se comprueba después
AJUSTE = """window.addEventListener('load',function(){
Promise.all(['800 72px Manrope','600 30px Manrope','600 72px Literata','italic 400 54px Literata'].map(function(f){return document.fonts.load(f)}))
.then(function(fs){var h=document.querySelector('h1'),x=document.querySelector('.texto'),
a=document.querySelector('.sello')||document.querySelector('.marca'),t=72;
var n=h.querySelectorAll('br').length;
function partido(){return n&&Math.round(h.offsetHeight/parseFloat(getComputedStyle(h).lineHeight))>n+1}
while(t>44&&(partido()||x.getBoundingClientRect().top-a.getBoundingClientRect().bottom<26)){t-=2;h.style.fontSize=t+'px'}
var b=document.body;b.dataset.letras=fs.every(function(f){return f.length})?'si':'no';
b.dataset.rotas=[].filter.call(document.images,function(i){return !i.naturalWidth}).length;
b.dataset.alto=innerWidth+'x'+innerHeight;b.dataset.listo=t})})"""

def lineas(s):
    return '<br>'.join(texto(x) for x in s.split('\n'))

def pagina(clave):
    d = T[clave]
    es_tcd, medallon = de_org(clave)
    css = CSS % COL
    css = ':root{--grano:url("%s")}' % GRANO + css
    if d['marca']:
        marca = html.escape(d['marca'])
    else:
        lomos = ''.join(f'<i style="background:{COL[k]}"></i>' for k in ('lago', 'montana', 'viento', 'rio', 'bosque'))
        marca = f'<span class="lomos">{lomos}</span>Tu Clínica Digital'
    sello, objeto = '', d['objeto']
    if medallon:
        src = img(f'imgs/organico/{medallon}.webp')
        if objeto == 'MEDALLA':
            objeto = f'<div class="grande"><img src="{src}" alt=""></div>'
        elif 'class="tapa"' not in objeto:   # la tapa ya trae el dibujo y su aro
            sello = f'<img class="sello" src="{src}" alt="">'
    # donde la marca o el título ya dicen su nombre, la firma no se repite
    firma = '' if d['marca'] or 'Javo Katz' in d['titulo'] else 'JAVO KATZ'
    titulo = lineas(d['titulo'])
    sobre = COL['tinta'] if d['color'] in CON_TINTA else COL['crema']
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><link rel="stylesheet" href="{LETRAS}"><style>{css}</style></head>
<body class="{'tcd' if es_tcd else 'libro'}"><div class="c"><div class="izq">
<div class="marca">{marca}</div>{sello}
<div class="texto"><h1>{titulo}</h1>
<p>{lineas(d['bajada'])}</p></div>
<div class="hilo"><i></i></div><div class="firma">{firma}</div>
</div><div class="panel" style="--c:{COL[d['color']]};--s:{sobre}">{objeto}</div></div><script>{AJUSTE}</script></body></html>"""

def navegador():
    casa = os.environ.get('LOCALAPPDATA', '')
    rutas = [os.environ.get('OG_CHROME')]
    rutas += glob.glob('E:/Videos/node_modules/.remotion/chrome-headless-shell/win64/*/chrome-headless-shell.exe')
    rutas += glob.glob(casa + '/ms-playwright/chromium_headless_shell-*/*/*headless*shell*')
    rutas += ['C:/Program Files/Google/Chrome/Application/chrome.exe', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
    for r in rutas:
        if r and os.path.exists(r):
            return r
    sys.exit('No encuentro Chrome: indica la ruta en OG_CHROME')

def main():
    salida = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else REPO / 'imgs/og'
    salida.mkdir(parents=True, exist_ok=True)
    claves = sys.argv[2:] or [k for k in T if k not in CONGELADAS]
    tmp = pathlib.Path(tempfile.mkdtemp(prefix='og-html-'))
    base = [navegador(), '--headless', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
            '--window-size=1200,630', '--allow-file-access-from-files', '--virtual-time-budget=12000',
            f'--user-data-dir={tmp / "perfil"}']
    mal, chicos = [], []
    for k in claves:
        f = tmp / f'{k}.html'; png = tmp / f'{k}.png'
        f.write_text(pagina(k), encoding='utf-8')
        dom = subprocess.run(base + [f'--screenshot={png}', '--dump-dom', f.as_uri()], capture_output=True, timeout=90).stdout.decode('utf-8', 'replace')
        dato = dict(re.findall(r'data-(letras|rotas|alto|listo)="([^"]*)"', dom.split('<body', 1)[-1].split('>', 1)[0]))
        if not png.exists():   # algunos Chrome no hacen las dos cosas a la vez
            subprocess.run(base + [f'--screenshot={png}', f.as_uri()], capture_output=True, timeout=90)
        if dato.get('letras') != 'si' or dato.get('rotas') != '0' or dato.get('alto') != '1200x630':
            mal.append(f'{k} {dato}')
        elif int(dato['listo']) <= 52:
            chicos.append(f"{k} {dato['listo']}px")
        im = Image.open(png).convert('RGB')
        assert im.size == (1200, 630), (k, im.size)
        im.save(salida / f'{k}.jpg', quality=86, optimize=True, progressive=True)
    pesos = [os.path.getsize(salida / f'{k}.jpg') // 1024 for k in claves]
    print(len(claves), 'tarjetas en', salida, f'· {min(pesos)}-{max(pesos)} KB')
    print('título chico:', ', '.join(chicos) or 'ninguno')
    if mal:
        sys.exit('REVISAR (letras, imágenes o tamaño):\n' + '\n'.join(mal))

if __name__ == '__main__':
    main()
